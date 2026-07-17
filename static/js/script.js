// ======================================
// Rudra Textile By Sonu
// Premium JavaScript
// ======================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("Rudra Textile Website Loaded Successfully.");

    // Auto Close Flash Messages
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            if (bootstrap.Alert.getOrCreateInstance(alert)) {

                bootstrap.Alert.getOrCreateInstance(alert).close();

            }

        }, 3000);

    });

});


// ==============================
// Navbar Background on Scroll
// ==============================

window.addEventListener("scroll", function () {

    const navbar = document.querySelector(".navbar");

    if (window.scrollY > 60) {

        navbar.style.background = "#07162b";

        navbar.style.transition = ".4s";

        navbar.style.boxShadow = "0px 8px 20px rgba(0,0,0,.25)";

    }

    else {

        navbar.style.background = "#0b1f3a";

        navbar.style.boxShadow = "none";

    }

});


// ==============================
// Smooth Button Hover
// ==============================

const buttons = document.querySelectorAll(".btn");

buttons.forEach(function(btn){

    btn.addEventListener("mouseenter",function(){

        btn.style.transform="translateY(-3px)";

        btn.style.transition=".3s";

    });

    btn.addEventListener("mouseleave",function(){

        btn.style.transform="translateY(0px)";

    });

});


// ==============================
// Counter Animation
// ==============================

const counters = document.querySelectorAll(".stats-section h1");

let started = false;

window.addEventListener("scroll", function () {

    const stats = document.querySelector(".stats-section");

    if (!stats) return;

    const position = stats.offsetTop - 400;

    if (window.scrollY > position && !started) {

        started = true;

        counters.forEach(counter => {

            const target = parseInt(counter.innerText);

            if (isNaN(target)) return;

            let count = 0;

            const speed = target / 80;

            const update = () => {

                count += speed;

                if (count < target) {

                    counter.innerText = Math.floor(count) + "+";

                    requestAnimationFrame(update);

                }

                else {

                    counter.innerText = target + "+";

                }

            };

            update();

        });

    }

});


// ==============================
// Image Hover Effect
// ==============================

const heroImage = document.querySelector(".hero-image");

if(heroImage){

heroImage.addEventListener("mouseenter",function(){

heroImage.style.transform="scale(1.04)";

heroImage.style.transition=".4s";

});

heroImage.addEventListener("mouseleave",function(){

heroImage.style.transform="scale(1)";

});

}


// ==============================
// Current Year Footer
// ==============================

const footer = document.querySelector(".footer .text-center");

if(footer){

const year = new Date().getFullYear();

footer.innerHTML = `© ${year} Rudra Textile By Sonu | All Rights Reserved`;

}