function addItem(){
    let name = document.getElementById("hardware_part").value
    let price = document.getElementById("price").value 
    fetch("/add", 
        {
            method: "post",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                "hardware_part": name,
                "price": price
            })
        }
    )
    .then(() => location.reload())
}

function clearAll(){
    fetch("/clear",
        {
            method: "post",
        }
    )
    .then(() => location.reload())
}