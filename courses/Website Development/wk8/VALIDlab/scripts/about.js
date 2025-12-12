const hero = document.querySelector('.hero');
const slider = document.querySelector('.slider');
const hamburger = document.querySelector('.hamburger');
const aheadline = document.querySelector('.aheadline');
const ap = document.querySelector('.ap');
const navLinks = document.querySelector('.nav-links');
const links = document.querySelectorAll('.nav-links li');
const nav = document.querySelector('.nav');
const footer = document.querySelector('.footer');

hamburger.addEventListener("click", () => {
    navLinks.classList.toggle("open");
    links.forEach(link => {
        link.classList.toggle("fade");
    })
})

const tl = new TimelineMax();

tl.fromTo(hero, 1, {height: "0%"}, {height: "80%", ease: Power2.easeInOut})
.fromTo(hero, 1.2, {width: "100%"}, {width: "80%", ease: Power2.easeInOut})
.fromTo(slider, 1.2, {x: "-100%"}, {x: "0%", ease: Power2.easeInOut}, "-=1.2")
.fromTo(hamburger, 0.5, {opacity: 0, x: 30}, {opacity: 1, x: 0}, "-=0.4")
.fromTo(aheadline, 0.5, {opacity: 0, x: 0}, {opacity: 1, x: 0}, "-=0.4")
.fromTo(ap, 0.5, {opacity: 0, x: 0}, {opacity: 1, x: 0}, "-=0.4")
.fromTo(footer, 0.5, {opacity: 0, x: 0}, {opacity: 1, x: 0}, "-=0.4")