const add_button = document.getElementById('button_click');


add_button.addEventListener("click", addBoat);


function addBoat() {
    alert("new boat added");
    console.log("add button clicked");
}


function commandValue() {
    const message_field = document.getElementById('msg_field');
    let value = message_field.value;
    if (message_field.value === ' ') {
        alert("please enter a command")
    } else {
        alert(value);
    }
    console.log(value);
}






