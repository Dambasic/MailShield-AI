async function predictSpam(){

const email=document.getElementById("email").value.trim();

if(email===""){
alert("Please enter an email.");
return;
}

const response=await fetch("/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:email
})

});

const data=await response.json();

document.getElementById("output").classList.remove("hidden");

const prediction=document.getElementById("prediction");

const bar=document.getElementById("bar");

const confidence=document.getElementById("confidence");

let value=data.confidence ?? 100;

bar.style.width=value+"%";

if(data.prediction==="Spam"){

prediction.innerHTML="🚨 Spam Email";

prediction.className="spam";

bar.style.background="#ef4444";

}else{

prediction.innerHTML="✅ Safe Email";

prediction.className="ham";

bar.style.background="#22c55e";

}

confidence.innerHTML="Confidence : "+value.toFixed(2)+"%";

}