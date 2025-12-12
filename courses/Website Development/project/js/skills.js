TweenMax.defaultEase = Linear.easeOut;

new fullpage("#skillsfullpage", {
  //options here
  autoScrolling: true,
  navigation: true,
  onLeave: (origin, destination, direction) => {
    const section = destination.item;
    const title = section.querySelector("h1");
    const tl = new TimelineMax({ delay: 0.5 });
    tl.fromTo(title, 0.5, { y: "10", opacity: 0 }, { y: "0", opacity: 1 });
  }
});

const hamburger = document.querySelector(".menu");
const hamburgerLines = document.querySelectorAll(".menu line");
const navOpen = document.querySelector(".nav-open");
const skills = document.querySelector(".skills");
const interests = document.querySelector(".interests");
const contact = document.querySelector(".contact");
const logo = document.querySelector(".logo");

const tl = new TimelineMax({ paused: true, reversed: true });

tl.to(navOpen, 0.5, { y: 0 })
  .fromTo(skills, 0.5, { opacity: 0, y: 10 }, { opacity: 1, y: 0 }, "-=0.1")
  .fromTo(interests, 0.5, { opacity: 0, y: 10 }, { opacity: 1, y: 0 }, "-=0.5")
  .fromTo(contact, 0.5, { opacity: 0, y: 10 }, { opacity: 1, y: 0 }, "-=0.5")
  .fromTo(logo, 0.2, { color: "white" }, { color: "rgb(16, 16, 34)" }, "-=1")
  .fromTo(hamburgerLines, 0.2, { stroke: "white" }, { stroke: "black" }, "-=1");

hamburger.addEventListener("click", () => {
  tl.reversed() ? tl.play() : tl.reverse();
});

const th1 = document.querySelector("#th1");
const htmlopen = document.querySelectorAll("#html-open");
const th2 = document.querySelector("#th2");
const cssopen = document.querySelectorAll("#css-open");
const th3 = document.querySelector("#th3");
const jsopen = document.querySelectorAll("#js-open");
const th4 = document.querySelector("#th4");
const pythonopen = document.querySelectorAll("#python-open");

const tl1 = new TimelineMax({ paused: true, reversed: true });

tl1.to(htmlopen, 0.2, { opacity: 0 })
  .fromTo(htmlopen, 0.5, { opacity: 0 }, { opacity: 0.9 });

th1.addEventListener("click", () => {
  tl1.reversed() ? tl1.play() : tl1.reverse();
});

const tl2 = new TimelineMax({ paused: true, reversed: true });

tl2.to(cssopen, 0.2, { opacity: 0 })
  .fromTo(cssopen, 0.5, { opacity: 0, }, { opacity: 0.9, });

th2.addEventListener("click", () => {
  tl2.reversed() ? tl2.play() : tl2.reverse();
});

const tl3 = new TimelineMax({ paused: true, reversed: true });

tl3.to(jsopen, 0.2, { opacity: 0 })
  .fromTo(jsopen, 0.5, { opacity: 0, }, { opacity: 0.9, });

th3.addEventListener("click", () => {
  tl3.reversed() ? tl3.play() : tl3.reverse();
});

const tl4 = new TimelineMax({ paused: true, reversed: true });

tl4.to(pythonopen, 0.2, { opacity: 0 })
  .fromTo(pythonopen, 0.5, { opacity: 0, }, { opacity: 0.9, });

th4.addEventListener("click", () => {
  tl4.reversed() ? tl4.play() : tl4.reverse();
});