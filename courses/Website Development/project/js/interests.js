TweenMax.defaultEase = Linear.easeOut;

new fullpage("#intfullpage", {
  autoScrolling: true,
  navigation: true,
  onLeave: (origin, destination, direction) => {
    const section = destination.item;
    const title = section.querySelector("h1");
    const tl = new TimelineMax({ delay: 0.5 });
    tl.fromTo(title, 0.5, { y: "20", opacity: 0 }, { y: 0, opacity: 1 });

    if(destination.index === 0){
      const pint = document.querySelector("#pint1");
      const imgint = document.querySelector("#intvio");

      tl.fromTo(pint, 0.5, { x: "-20", opacity: 0 }, { x: 0, opacity: 1 })
      .fromTo(imgint, 0.5, { x: "20", opacity: 0 }, { x: 0, opacity: 1 }, "-=0.5");
    }
    if(destination.index === 1){
      const pint = document.querySelector("#pint2");
      const imgint = document.querySelector("#intlang");

      tl.fromTo(pint, 0.5, { x: "-20", opacity: 0 }, { x: 0, opacity: 1 })
      .fromTo(imgint, 0.5, { x: "20", opacity: 0 }, { x: 0, opacity: 1 }, "-=0.5");
    }
    if(destination.index === 2){
      const pint = document.querySelector("#pint3");
      const imgint = document.querySelector("#intread");

      tl.fromTo(pint, 0.5, { x: "-20", opacity: 0 }, { x: 0, opacity: 1 })
      .fromTo(imgint, 0.5, { x: "20", opacity: 0 }, { x: 0, opacity: 1 }, "-=0.5");
    }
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
  .fromTo(hamburgerLines, 0.2, { stroke: "white" }, { stroke: "black" }, "-=1"
  );

hamburger.addEventListener("click", () => {
  tl.reversed() ? tl.play() : tl.reverse();
});