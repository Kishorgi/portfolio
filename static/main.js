document.documentElement.classList.add("js");

document.querySelectorAll(".tilt").forEach(function (el) {
  el.addEventListener("mousemove", function (e) {
    var r = el.getBoundingClientRect();
    var x = (e.clientX - r.left) / r.width - 0.5;
    var y = (e.clientY - r.top) / r.height - 0.5;
    el.style.transform =
      "perspective(800px) rotateY(" + x * 14 + "deg) rotateX(" + -y * 14 + "deg) scale(1.03)";
  });
  el.addEventListener("mouseleave", function () {
    el.style.transform = "";
  });
});

var io = new IntersectionObserver(function (entries) {
  entries.forEach(function (e) {
    if (e.isIntersecting) {
      e.target.classList.add("in");
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll(".rv").forEach(function (el) {
  io.observe(el);
});