const chat = document.getElementById("chat");
const input = document.getElementById("message");
const send = document.getElementById("send");


function addMessage(text, cls){

    const div = document.createElement("div");

    div.className = `message ${cls}`;

    div.textContent = text;

    chat.appendChild(div);

    chat.scrollTop = chat.scrollHeight;
}


async function sendMessage(){

    const message = input.value.trim();

    if(!message) return;

    addMessage(message,"user");

    input.value = "";

    try{

        const response = await fetch(
            "http://localhost:5000/chat",
            {
                method:"POST",
                headers:{
                    "Content-Type":"application/json"
                },
                body:JSON.stringify({
                    message
                })
            }
        );

        const data = await response.json();

        addMessage(data.reply,"ai");

    }
    catch(error){

        addMessage(
            "Server not running.",
            "ai"
        );

    }
}


send.addEventListener(
    "click",
    sendMessage
);

input.addEventListener(
    "keydown",
    (e)=>{
        if(e.key==="Enter"){
            sendMessage();
        }
    }
);