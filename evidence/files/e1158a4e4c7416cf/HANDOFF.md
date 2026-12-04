# #970: включатель LV_M07_PH_33001 — bounded source handoff

03.12.2026. Запрос kvvbor: https://github.com/Bless-Online-Resurrection/Bless-Online-Resurrection/issues/970#issuecomment-7358975675 . Actual comment сохранён в REQUEST-7358975675.json. Выбрана **только сцена LV_M07_PH_33001**;33005/P06/QuestInfo/RE-01/Пантера не исследовались заново. Результат source-only, без публикации и изменения кода.

**Найден native переключатель cached-условия сцены и точный manager input. Не найден upstream quest/network caller, задающий этот input.** Нельзя объявить сцену автоматически активной по наличию package/XML либо считать server phasing уже реализованным.

## 1. Первичный parent и phase-domain

Source `J:/Relocated/Workspaces/BlessOnlineResurrection/client/Steam-3910747/BLGame/CookedContent/GameResource/LV_M07_P.umap`, SHA256 `9f1e9522bcb9f2a5d753163b6b4c2220fe66df9960968b94d941b38b6d819c54`.

* Export **5**, class **LevelStreamingByPlayerWorld**, outer44=World/TheWorld. Offset1861283,size184. Все property bytes разобраны доend184; rawrecord приложен (LV_M07_P-export5.bin), SHA `6902acf69b93140f88280852d58eef1843999b7b863a46b7e818e81f10c30bdb`.
* Conditions: ровно **1** WorldCondition: `WorldType=CEWorldMap_T_PHASEFIELD`, `WorldCid=33001`.
* PackageName rawFName `(name95=LV_M07_PH,number33002)`, bytes `5f000000ea800000`, соответствует существующему **LV_M07_PH_33001.umap**. Source file SHA `c7e920dc17f52a28973e388f03d841459e99a518ca702a56409368cb81cbb2c3`. Это не выдуманный PH/PH1 alias; содержимое сцены/Matinee не извлекалось повторно.
* Явных parent-properties кроме Conditions/PackageName/DrawColor у этого record нет. Отсутствующий tag не объявляется runtime-default без отдельного proof.

Actual WorldInfo.xml SHA `68db1bc41a1db3da6c549104fa9c88501644a26e59108db2c3e97ed7a415fdaa`, **строки2713–2716**: `phaseFieldInfo phase_field_id=33001, code_name=Bless_Field_M07_PH1, worldMap_id=Bless_P, volume=M07_sanctum_life_ins_00`, TransitionFX2 дляin/out. Полный primary-node/rawexcerpt приложен.

**33001 здесь phase CID, не QuestID.** По совпавшему числу или имени не установлен quest activation/complete relation. В том же WorldInfo числовое33001 встречается и в отдельном instant_field_id namespace; выбрана именно phase_field_id запись. StageIndex/quest predicates из этих записей не выдуманы.

## 2. Qualified native receiver класса

Actual Bless.exe SHA `9cbdffabf37b4873b6841a254bcc9c9f9f2c635add9912612c80d6aa25776812` (все адреса RVA hex).

UC `LevelStreamingByPlayerWorld extends LevelStreamingPerDivisionContents native`; единственное собственное объявленное поле — `array<WorldCondition> Conditions`, struct содержит WorldType/WorldCid. UC и metadata exports52801..52805 приложены. UC SHA `fec381f48a7733e42c07d6fb95ed771fc749e0b9ecfaf1fdc3afd97c2a39c169`.

Native literal4E1D8B2 →LEA286B902 в factory **286B890** →4FE7D0 с literalclassname, instance-size130 и ctor-pointer **286AAC0** →ownctor writes **vtable4E33590** на286AAD9. Это class/name/receiver qualification **до** чтения его consumer, не выбор по соседнемуклассу/offset.

Actual slots этого vtable:

| Slot | Cell | Target |
|---|---|---|
|260|4E337F0|28512A0|
|268|4E337F8|2851310|
|288|4E33818|EBB1F0 (уже известный tail268)|
|290|4E33820|EBB200 (уже известный return0)|
|40|4E335D0|5A4190 (genericPostLoad, не новый Conditionsconsumer)|

**Главный найденный consumer2534150** вызовом25341C6→factory286B890 связывает classcache5F009E8 именно сByPlayerWorld. При nonnullcache пропускает только records сmatchingclass/super-chain. Приnullcacheпослеinitnativeимеет fallbackprocessingpath; оннеобъявляетсявалиднымclassguard. Обычный source-consistent classbinding здесь подразумеваетуспешныйclasscache.

## 3. Native predicate: оба поля, не QuestID

**2534150 —74 own instructions,5UNWчастей,RET2534292,gaps0.** EntryRCX=M; World/providerEBFC10 даёт текущийW. ПеребираютсяW.array5A4/count5AC, не произвольные assets.

Для actualByPlayerWorld R consumer читает nativearray data**R+11C**, count**R+124**, stride8. Каждый element содержит byteType+0 иint32CID+4. Это class-bound соответствие единственному declaredConditions/WorldCondition layout; generatedproperty-offset/serializer writerне раскрывался отдельно. Offset11C не выведенизdeclarationorder/parentpadding. Применение authored184bytes кживомуR сохраняет обычнуюграницу source-consistent nativepropertyloading, не runtime-memoryснимок.

Точная логика:

```text
R.CC &= ~0x180
for each element:
    if element.Type == 7: R.CC |= 0x80
    if M.FC == element.Type AND M.100 == element.CID:
        R.CC |= 0x180
        break
```

Type7-specialcase исходный; для **единственного PHASEFIELD4/33001** в выбранномrecord он не применяется. Поэтому перед downstreamgates bits7/8 устанавливаются iff **M.FC==4 AND M.100==33001**, иначе оба очищаются. Несколькоэлементов имеютnativefirstmatch/OR-law, но для этого single-elementсценария нового AND/OR выбора нет.

### Type/CID domains

В primaryCEWorldMapType PHASEFIELD ordinal **4**. **M.100 — CurrentWorldWrapperCID**, ане CurrentWorldCID M.F8: использован ужеqualifiedименованный getter/setter proof (manager.v260→252D390/M100;v268→252D3A0/M100). M.FC — nativeworldtype. Полные pins существующего nativebridge вTYPE-AND-CID-DOMAINS.json.

**Не подставлять ordinal4 механически в SC61.** Уже доказанный отдельныйSC61converter maps raw3→nativePHASEFIELD4. Здесьнетproof, чтоSC61 вызываетниженазванныйphase setter сCID33001. Никакого новогоopcode/packet/instance_idвwireнепредлагается.

## 4. Первичный native state input: включить / выключить

Qualified immediate caller **2566AF0** (342 own instructions,RET256705F,gaps0; другиеcalleesнераскрыты) принимает M=RCX, nativeType=DL, CID=R8D, enable=R9D.

На normal enable!=0 path exactownstores:

*2566C28: M.100=originalR8D;
*2566C34: M.FC=zeroextendedoriginalDL.

На disable==0 path2566F63..F80 **только если оба текущих поля совпадают с входной парой**, M.100=-1 иM.FC=0; для другойпары поля не сбрасываются. Поэтому concreteinput выбранной сцены — nativeType4/CID33001/enable!=0; выключение — тажепара/enable0. Это фактыприёмника, **не команда отправлять неустановленныйpacket**.

Внутренние stale/load/otherworld helpers2566AF0 не реконструированы. Полные342owninstructionsсохранены; значенийotherargs/globalmodesнаживомклиентенеутверждается.

## 5. Момент применения, load/unload-request и предел

Consumer вызываетсяна **25677F5** внутри managerupdate **2567780**: если globalWorld5CB0C98nonnull, доstate-dispatch ибезcallerперезаписиRCX=M. Далее соответствующиеstatebranches вызывают существующийstreamingworker286E670 сR8D0. Этотowner используетXMM1delta-likeinput, но точнаяtick/frameрегистрациявданномсрезе не раскрыта. Нельзя обещатьреальные1frame/мсек.

Такжеестьimmediateconsumer-call2566FAD из2566AF0, но **толькоприособыхgates/global597A234 иinputType7/enable**; оннеобъявляетсяimmediatephase4call. Длянашейphase4обновлениеcachedflagsдоказановmanagerupdatepath.

Собственные nativegates класса:

* **28512A0/v260**: если global597A03C==0 —return1; иначеclearCC.bit15, читаетbit7; приbit7set пересчитываетегочерезCC.bit12 ? R118.bit0 : существующийEC55E0 gate. Возвращаетполученныйbit7.
* **2851310/v268**: если global597A03C!=0 —returnbit7&&bit8. Иначе приglobal596EF68!=0 —0,иначеCC.bit3.

Эти modesнеименуются«игра/редактор»безbinding инефиксируютсякакживыезначения. Приобычнойветке597A03C!=0 mismatchпарыснимаетобаrequestbits; приmatch родительскийreadinessgateещёможетподавитьrequest. Это **request/precondition**, не мгновенноевыгружаниеasset.

Сохранённыйworker286E670 вызываетv260/268/290/288 вrecord-loop;определяетEDI/R12/R13; затемприфлагах иcurrentloadedstateпередаётRвсуществующийapply EC7DD0 на286EBC0 иflushdispatcher25A2090 на286ECEE. LoadrequestsдалееимеютужеисточниковуюцепьEC97D0→name-basedasyncsubmit→EC7BA0→R68publication (старыеpinsприложены,неперечитаны/неодобреныкакфазовоеwholePASS).

**Точныймоментполногоunload/removal послеmismatchне закрыт:** workerимеетдругиеCC/global/readiness/currentR68guards. Не объявляются исчезновениеNPC,servervisibility,completionquests илиfullcache/geometrypermission. Уmanagerupdateown167instructionsосталсяexternaljump1C47410 сдругимUNWroot;нетclaimполногоtransitiveCFG. Важныйconsumer-callпредшествуетэтойгранице;каллеиграфнеоткрыт.

## 6. Открытый точный источник, пригодный для следующей передачи

Client-sideполучательпарыивычислениеpredicateустановлены. **Не установлен upstream producer/caller2566AF0, которыйвыбирает phase4/33001 иenableflagизконкретногоserverinput/события/квеста.** Это один конкретныйbinder-input,не«исследоватьвсюMMO». Покаоннепривязан,нельзяобъявитьSC84/QuestInfo/ID33001илиvolume-nameвXMLреальнымисполнителемphase-переключения. Никакогоавторскогоправиладляквеста/state/schemaизданныхнепридумано.

ОтдельноограниченоструктурноесопоставлениеConditionsnativearray сpropertyloading; это не новый serializer API. Sourceпроекцияиruntimeисполнениеразделены.

Всеnewnativeownbodiesостались<=512instructionsкаждый (factory35,ctor11,gates29/17,consumer74,registration23,setter342,managerupdate167). Registrationtail4D7490 иmanagerupdateexternaljumpнеразворачивались. Сценапоэтойквитанциинеобъявленаready/работающей/сломанной/ALLOW.

## Evidence / ограничения

RAW parentrecord,primaryXML/UCexcerpts,sourcecomment,actual8bytevtables,qualifiedfactorycallers,ownASM/UNW/CFG,перепользованныепины—вэтойпапке; полныйmanifest EVIDENCE.json. Старыйpartialreadgate268файл не считаетсяcomplete: конечный17-instructionCFGвPOSTLOAD-BINDING-AND-GATE268.json. Уmanagerupdateиспользуетсяcorrectroot2567780подкаталог,непервоначальныйmid-chunkexcerpt.

ИспользованразрешённыйanalysisMapPackagedatareader; server/runtimeпроектнеимпортировался. Нет новых packages/assets extraction, cache/client/Steam/source/schema/runtimeизменений, тестов/AST/compile/game/server/SQL/DB/nativeexecution. Существующиеboundedreadersпереиспользованыinmemory. GitHubтолькоread actualcomment; сообщений/публикаций/контактаReversechatнебыло.
