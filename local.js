document.addEventListener('click',event=>{
 const button=event.target.closest('button,a')
 if(button && /quote/i.test([button.textContent,button.title,button.ariaLabel].join(' '))){
 event.preventDefault()
 event.stopImmediatePropagation()
 alert('Local copy • Quote requests and server uploads are disabled. Use the editor’s export controls to save your design.')
 }
},true)
