function renderReleases(){
  const target=document.getElementById('release-results');
  target.replaceChildren();
  const ordered=[...releases].sort((a,b)=>(b.date||'').localeCompare(a.date||'')||(b.time||'').localeCompare(a.time||'')||a.label.localeCompare(b.label,'ru'));
  const installed=ordered.filter(r=>r.status==='installed'&&r.kind!=='launcher');
  const prod=installed.find(r=>r.label.endsWith('· Прод'));
  const local=installed.find(r=>r.label.endsWith('· Локально'));
  target.append(node('p','release-notice','Дата и время указаны по Москве. Установка и проверка в игре учитываются отдельно.'));
  let date=null, list=null;
  for(const r of ordered){
    if(date!==(r.date||'')){
      date=r.date||'';
      const day=node('section','release-day');
      const title=date?date.split('-').reverse().join('.'):'Дата не указана';
      day.append(node('h2','release-date',title));
      list=node('div','release-day-list');day.append(list);target.append(day);
    }
    const row=node('article','release-row'), meta=node('div','release-meta');
    const heading=node('h3','release-label',r.label);
    heading.append(node('span','release-count',String(r.items.length)));meta.append(heading);
    const states={implemented:'Реализовано',built:'Собрано',installed:'Установлено'};
    let status=states[r.status]||'Историческая запись';
    if(r.time)status+=' в '+r.time+' МСК';
    const current=r===prod||r===local;
    if(current)status=(r===prod?'Последняя установка на проде':'Последняя локальная установка')+(r.time?' · '+r.time+' МСК':'');
    meta.append(node('span','release-state'+(current?' release-current':''),status));
    if(r.source){const proof=link(r.source,'Запись о выпуске');proof.className='release-proof';meta.append(proof)}
    const changes=node('ul','release-changes');
    for(const title of r.items){
      const item=node('li','',r.descriptions?.[title]||title);changes.append(item);
    }
    if(!r.items.length&&r.scope)changes.append(node('li','',r.scope));
    row.append(meta,changes);list.append(row);
  }
}
