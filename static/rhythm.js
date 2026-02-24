(function() {
    // 1. DATA SETUP - Grabbing information from the hidden HTML inputs
    var beatInput = document.getElementById('beatData');
    var winInput = document.getElementById('windowData');

    if (!beatInput || !winInput) {
        console.error("Data inputs not found! Make sure play.html has the hidden inputs.");
        return;
    }

    var beats = JSON.parse(beatInput.value);
    var winSize = parseFloat(winInput.value);
    var totalTime = beats[beats.length - 1] + 0.5; // Seconds
    
    var indicator = document.getElementById('indicator');
    var feedback = document.getElementById('feedback');
    var track = document.getElementById('track');
    
    var start = Date.now();
    var hits = 0;
    var consumed = new Array(beats.length).fill(false);
    var active = true;
    var isLocked = false; // The Anti-Mash switch

    // 2. INITIALIZE TRACK - Draw the target lines (green markers)
    beats.forEach(function(beatTime) {
        var marker = document.createElement('div');
        marker.className = 'beat-marker';
        marker.style.left = (beatTime / totalTime * 100) + "%";
        track.appendChild(marker);
    });

    // 3. THE ANIMATION LOOP - Moves the yellow bar
    function animate() {
        if (!active) return;

        var elapsed = (Date.now() - start) / 1000; 
        var progress = (elapsed / totalTime) * 100;

        if (progress <= 100) {
            indicator.style.left = progress + "%";
            requestAnimationFrame(animate);
        } else {
            active = false;
            // Calculate final multiplier
            var multi = (1 + (hits * 0.11)).toFixed(2);
            feedback.innerText = "Spell Finished! Multiplier: " + multi + "x";
            feedback.style.color = "white";
        }
    }

    // 4. INPUT LOGIC - Handles Spacebar with Anti-Mash & Fizzle
    window.onkeydown = function(e) {
        // Only run if the game is active and NOT currently locked
        if (e.code === 'Space' && active && !isLocked) {
            var nowSec = (Date.now() - start) / 1000;
            var hitAny = false;

            // Check if current time matches any beat window
            beats.forEach(function(target, i) {
                if (!consumed[i] && Math.abs(nowSec - target) < winSize) {
                    consumed[i] = true;
                    hits++;
                    hitAny = true;
                    
                    feedback.innerText = "PERFECT!";
                    feedback.style.color = "cyan";
                    
                    // Reset color after a brief flash
                    setTimeout(function() { 
                        if(active && !isLocked) feedback.style.color = "white"; 
                    }, 200);
                }
            });

            // fizzle logic: If no beats were hit, trigger a penalty and visual feedback
            if (!hitAny) {
                isLocked = true; //physical lockout to prevent spamming
                
                feedback.innerText = "FIZZLE!";
                feedback.style.color = "#ff0055";
                track.classList.add('fizzle'); // glow red flash
                
                // subtraction penalty for mashing: Reduce mult
                if (hits > 0) hits -= 0.5;

                //cooldown that doesn't work idk
                setTimeout(function() {
                    isLocked = false;
                    track.classList.remove('fizzle');
                    if(active) {
                        feedback.innerText = "Recovered...";
                        feedback.style.color = "white";
                    }
                }, 400);
            }
        }
    };
    animate();
})();