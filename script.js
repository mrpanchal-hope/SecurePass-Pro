// ==========================
// MATRIX RAIN EFFECT
// ==========================

const canvas = document.getElementById("matrix");
const ctx = canvas.getContext("2d");

canvas.height = window.innerHeight;
canvas.width = window.innerWidth;

const letters =
"01ABCDEFGHIJKLMNOPQRSTUVWXYZ@$#%&*";

const fontSize = 14;

const columns =
Math.floor(canvas.width / fontSize);

const drops = [];

for(let i = 0; i < columns; i++){
    drops[i] = 1;
}

function drawMatrix(){

    ctx.fillStyle =
    "rgba(0,0,0,0.05)";

    ctx.fillRect(
        0,
        0,
        canvas.width,
        canvas.height
    );

    ctx.fillStyle = "#00ff66";

    ctx.font =
    fontSize + "px monospace";

    for(let i = 0; i < drops.length; i++){

        const text =
        letters.charAt(
            Math.floor(
                Math.random() *
                letters.length
            )
        );

        ctx.fillText(
            text,
            i * fontSize,
            drops[i] * fontSize
        );

        if(
            drops[i] * fontSize >
            canvas.height &&
            Math.random() > 0.975
        ){
            drops[i] = 0;
        }

        drops[i]++;

    }

}

setInterval(drawMatrix, 35);


// ==========================
// PASSWORD TOGGLE
// ==========================

function togglePassword(){

    let password =
    document.getElementById("password");

    if(password.type === "password"){

        password.type = "text";

    }
    else{

        password.type = "password";

    }

}


// ==========================
// LIVE STRENGTH METER
// ==========================

function checkStrength(){

    let password =
    document.getElementById("password");

    if(!password) return;

    password =
    password.value;

    let score = 0;

    if(password.length >= 8)
        score += 25;

    if(/[A-Z]/.test(password))
        score += 25;

    if(/[0-9]/.test(password))
        score += 25;

    if(/[^A-Za-z0-9]/.test(password))
        score += 25;

    let fill =
    document.getElementById(
        "strength-fill"
    );

    let label =
    document.getElementById(
        "strength-label"
    );

    fill.style.width =
    score + "%";

    if(score <= 25){

        fill.style.background =
        "#ff3b30";

        label.innerHTML =
        "Threat Level: HIGH";

    }
    else if(score <= 50){

        fill.style.background =
        "#ff9500";

        label.innerHTML =
        "Threat Level: MEDIUM";

    }
    else if(score <= 75){

        fill.style.background =
        "#00d4ff";

        label.innerHTML =
        "Threat Level: LOW";

    }
    else{

        fill.style.background =
        "#00ff66";

        label.innerHTML =
        "Threat Level: SECURE";

    }

}


// ==========================
// SOC TERMINAL
// ==========================

const terminalLines = [

"[SYSTEM] Booting SecurePass X...",
"[MODULE] Loading entropy engine...",
"[MODULE] Connecting threat analyzer...",
"[MODULE] Initializing attack simulator...",
"[NETWORK] Secure connection established...",
"[STATUS] Threat Intelligence Ready...",
"[STATUS] System Online..."

];

let terminalIndex = 0;

function typeTerminal(){

    const terminal =
    document.getElementById(
        "terminal-output"
    );

    if(!terminal) return;

    if(
        terminalIndex <
        terminalLines.length
    ){

        const line =
        document.createElement("div");

        line.innerHTML =
        terminalLines[
            terminalIndex
        ];

        terminal.appendChild(line);

        terminal.scrollTop =
        terminal.scrollHeight;

        terminalIndex++;

    }

}

setInterval(typeTerminal, 900);


// ==========================
// INITIALIZE
// ==========================

window.onload = () => {

    checkStrength();

};


// ==========================
// RESIZE MATRIX
// ==========================

window.addEventListener(
    "resize",
    () => {

        canvas.width =
        window.innerWidth;

        canvas.height =
        window.innerHeight;

    }
);