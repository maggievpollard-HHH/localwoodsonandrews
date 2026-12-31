// Supply a Playwright page connected to a local static preview.
export async function worksheetPDF(page, id) {
  await page.evaluate(() => {
    document.querySelectorAll('a').forEach(link => {
      link.href = link.href.replace(location.origin, 'https://charlotte.woodsonandrews.com');
    });
    document.querySelector('[download]').parentElement.remove();
    document.querySelectorAll('input').forEach(field => {
      field.value = '';
      field.checked = false;
    });
    document.querySelector('output').remove();
    document.querySelectorAll('.interpretation, .tool-label').forEach(el => el.remove());
    const form = document.querySelector('[data-tool]');
    const next = form.nextElementSibling;
    next.style.breakBefore = 'page';
    const notes = document.createElement('div');
    notes.innerHTML = '<h2>My results and next steps</h2>' +
      '<p style="border-bottom:1px solid #506474;height:26px"></p>'.repeat(4);
    document.querySelector('aside').before(notes);
    const online = document.createElement('a');
    online.href = 'https://charlotte.woodsonandrews.com' + location.pathname;
    online.textContent = 'Open the interactive tool at ' + online.href;
    form.after(online);
  });
  return page.pdf({path:'resources/'+id+'/worksheet.pdf', format:'Letter', printBackground:true,
    margin:{top:'0.5in',bottom:'0.5in',left:'0.5in',right:'0.5in'}});
}
