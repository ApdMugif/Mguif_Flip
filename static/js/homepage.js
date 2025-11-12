

// =========================Icon of banner slitlymove on Mouse over=================================== 
$(document).ready(function() {
    $('.circle1,.circle2,.circle3,.circle4,.circle5,.circle6').on('mousemove', function(event) {
        var offsetX = event.clientX - $(this).offset().left;
        var offsetY = event.clientY - $(this).offset().top;

        // Adjust the shadow properties based on the mouse position
        var shadowX = offsetX / $(this).width() * 10; // You can adjust this factor
        var shadowY = offsetY / $(this).height() * 10; // You can adjust this factor

        // Update the box-shadow property
        $(this).css('box-shadow', shadowX + 'px ' + shadowY + 'px 8px rgba(0, 0, 0, 0.2)');

        // Adjust the position of the icon based on the mouse position
        var iconX = offsetX / $(this).width() * 10; // You can adjust this factor
        var iconY = offsetY / $(this).height() * 10; // You can adjust this factor

        // Update the transform property of the icon
        $(this).find('i').css('transform', 'translate(' + iconX + 'px, ' + iconY + 'px)');
    });

    // Reset the box-shadow and icon position when the mouse leaves the circle
    $('.circle1,.circle2,.circle3,.circle4,.circle5,.circle6').on('mouseleave', function() {
        $(this).css('box-shadow', '0px 4px 8px rgba(0, 0, 0, 0.3)');
        $(this).find('i').css('transform', 'translate(0, 0)');
    });
});
// =========================Icon of banner slitlymove on Mouse over END===================================

// =========================================Banner CARD fliping animation Home Page===================================
const bannerCards = document.querySelectorAll('.banner_card');
let currentIndex = 0;
let rotationInterval;

function rotateBannerCards() {
    bannerCards[currentIndex].classList.remove('active_banner');
    currentIndex = (currentIndex + 1) % bannerCards.length;
    bannerCards[currentIndex].classList.add('active_banner');
}

function startRotation() {
    rotationInterval = setInterval(rotateBannerCards, 2000);
}

function pauseRotation() {
    clearInterval(rotationInterval);
    bannerCards[currentIndex].classList.remove('active_banner');
}

// Initial setup
bannerCards[currentIndex].classList.add('active_banner');

// Rotate every 2 seconds
startRotation();

// Add event listeners for hover
bannerCards.forEach(card => {
    card.addEventListener('mouseover', pauseRotation);
    card.addEventListener('mouseout', startRotation);
});
//   =========================================Banner CARD fliping animation Home Page END===================================