// Preserve the existing battle engine while separating its two views.
const navSections=[...document.querySelectorAll('main > section')];
const navBar=document.createElement('nav');navBar.innerHTML='<a href="index.html">Faction selection</a> <span id="screen644"></span>';document.querySelector('header').after(navBar);
const render644=render;render=function(){render644();document.body.classList.toggle('muster644',!s.finalized);navSections[1].hidden=!s.finalized;navSections[2].hidden=!s.finalized;document.getElementById('screen644').textContent=s.finalized?' / Battlefield':' / Army Muster';};
// Put individual model controls in the selected formation datasheet, not below the board.
const draw644=draw;draw=function(){draw644();const panel=$('selected');for(const h of panel.querySelectorAll('h3'))if(h.textContent==='Formation casualties / Precision'){let n=h.nextElementSibling;h.remove();while(n&&n.matches('details')){let next=n.nextElementSibling;n.remove();n=next;}}};
const show644=show;show=function(id){show644(id);let a=s.army.find(x=>x.key===selected&&x.id===id);if(!a||!s.finalized)return;let root=s.army.find(x=>x.key===root63(a))||a;let details=$('details');details.insertAdjacentHTML('beforeend','<h3>Formation model management</h3>'+ordered642(root).map(modelPanel).join(''));};
render();
