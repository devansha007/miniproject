function karna(){
    document.getElementsByClassName("text")[1].style.color = "orange";
}
function add(){
    let count = Number(document.getElementById("disc").innerText) ;
    count++ ;
    document.getElementById("disc").innerText = count ;
    
if(count %2 == 0){
    document.getElementById("head").innerText = "Even Number" ;
}
else{
    document.getElementById("head").innerText = "Odd Number" ;
}
}

function dec(){
    let count = Number(document.getElementById("disc").innerText) ;
    count-- ;
    document.getElementById("disc").innerText = count ;
    
if(count %2 == 0){
    document.getElementById("head").innerText = "Even Number" ;
}
else{
    document.getElementById("head").innerText = "Odd Number" ;
}
}

let cat = document.getElementById("disc").innerText ;

console.log(cat);
