document.addEventListener('DOMContentLoaded',()=>{
  const menu=document.querySelector('.menu'), sidebar=document.querySelector('.sidebar');
  if(menu) menu.addEventListener('click',()=>sidebar.classList.toggle('open'));
  for(const form of document.querySelectorAll('#prasad-form,#screening-form')){
    form.addEventListener('htmx:afterRequest',e=>{
      const target=document.querySelector(e.detail.target?.id ? `#${e.detail.target.id}` : '#calc-result');
      if(!target)return;
      try{
        const data=JSON.parse(e.detail.xhr.responseText);
        if(data.error){target.innerHTML=`<b style="color:#b42318">${data.error}</b>`;return}
        target.innerHTML=Object.entries(data).map(([k,v])=>`<div><b>${k.replaceAll('_',' ')}</b>: ${v}</div>`).join('');
      }catch(_){}
    });
  }
  const chat=document.querySelector('#chat-form');
  if(chat){
    chat.addEventListener('submit',async e=>{
      e.preventDefault();
      const input=chat.querySelector('input'), text=input.value.trim(); if(!text)return;
      const box=document.querySelector('#chat-messages');
      box.insertAdjacentHTML('beforeend',`<div class="message user"></div>`);box.lastElementChild.textContent=text;input.value='';
      const csrf=document.querySelector('[name=csrfmiddlewaretoken]')?.value||getCookie('csrftoken');
      const response=await fetch(location.href,{method:'POST',headers:{'X-CSRFToken':csrf,'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({message:text})});
      const data=await response.json();
      box.insertAdjacentHTML('beforeend',`<div class="message ai"></div>`);box.lastElementChild.textContent=data.reply||data.error||'Unable to respond.';
      box.scrollTop=box.scrollHeight;
    });
  }
});
function getCookie(name){const value=`; ${document.cookie}`;const parts=value.split(`; ${name}=`);if(parts.length===2)return parts.pop().split(';').shift()}
