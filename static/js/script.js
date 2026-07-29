// Counter Animation

document.querySelectorAll(".counter").forEach(counter=>{

const target=+counter.dataset.target;

let count=0;

const increment=Math.max(1,Math.ceil(target/60));

function update(){

if(count<target){

count+=increment;

if(count>target)
count=target;

counter.innerText=count;

requestAnimationFrame(update);

}

}

update();

});


// Scroll Reveal

const observer=new IntersectionObserver(entries=>{

entries.forEach(entry=>{

if(entry.isIntersecting){

entry.target.classList.add("show");

}

});

});

document.querySelectorAll(".card").forEach(card=>{

card.classList.add("hidden");

observer.observe(card);

});


// Active Sidebar

document.querySelectorAll(".nav-link").forEach(link=>{

if(link.href===window.location.href){

link.classList.add("active");

}

});


// Ripple Effect

document.querySelectorAll(".dashboard-card").forEach(card=>{

card.addEventListener("mousemove",e=>{

const rect=card.getBoundingClientRect();

const x=e.clientX-rect.left;
const y=e.clientY-rect.top;

card.style.backgroundPosition=x+"px "+y+"px";

});

});


// Page Fade

window.onload=()=>{

document.body.style.opacity="1";

};