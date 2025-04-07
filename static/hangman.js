const canvas = document.getElementById('hangmanCanvas');
const ctx = canvas.getContext('2d');
let lastAttemptsLeft = null;  // Store the last drawn attempt count

// Set the drawing color to white
ctx.strokeStyle = "#f3eeee";  // Set the line color to white

 // Function to draw the hangman structure
 function drawGallows() {
    ctx.beginPath();
    ctx.moveTo(50, 280);  // Base
    ctx.lineTo(250, 280);
    ctx.moveTo(150, 280);  // Pole
    ctx.lineTo(150, 20);
    ctx.lineTo(200, 20);
    ctx.lineTo(200, 50);
    ctx.stroke();

}

function drawHangman(attemptsLeft) {
    console.log("Drawing hangman with", attemptsLeft, "attempts left");

     // Prevent re-drawing if attemptsLeft is outdated
     if (attemptsLeft === lastAttemptsLeft) return;
     lastAttemptsLeft = attemptsLeft;

     ctx.clearRect(0, 0, canvas.width, canvas.height);  // Clear canvas before re-drawing
     ctx.lineWidth = 2;

     drawGallows();


    let headX = 200;  // Adjusted x-position for alignment
    let headY = 69;   // Y-position remains the same
    let bodyStartY = headY + 21;  // Starts just below the head

    // Draw Hangman parts in sequence
    if (attemptsLeft <= 5) {  // Head
        ctx.beginPath();
        ctx.arc(headX, headY, 20, 0, 2 * Math.PI);
        ctx.stroke();
    }
    if (attemptsLeft <= 4) {  // Body
        ctx.beginPath();
        ctx.moveTo(headX, bodyStartY);
        ctx.lineTo(headX, bodyStartY + 70);
        ctx.stroke();
    }
    if (attemptsLeft <= 3) {  // Left arm
        ctx.beginPath();
        ctx.moveTo(headX, bodyStartY + 20);
        ctx.lineTo(headX - 30, bodyStartY + 40);
        ctx.stroke();
    }
    if (attemptsLeft <= 2) {  // Right arm
        ctx.beginPath();
        ctx.moveTo(headX, bodyStartY + 20);
        ctx.lineTo(headX + 30, bodyStartY + 40);
        ctx.stroke();
    }
    if (attemptsLeft <= 1) {  // Left leg
        ctx.beginPath();
        ctx.moveTo(headX, bodyStartY + 70);
        ctx.lineTo(headX - 30, bodyStartY + 110);
        ctx.stroke();
    }
    if (attemptsLeft === 0) {  // Right leg
        ctx.beginPath();
        ctx.moveTo(headX, bodyStartY + 70);
        ctx.lineTo(headX + 30, bodyStartY + 110);
        ctx.stroke();
    }
}
