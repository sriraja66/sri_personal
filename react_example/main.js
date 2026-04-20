const tatkalbook  = new Promise((resolve, reject) => {
    let boooking_success = false
    if (boooking_success)
        resolve()
    else
        reject()
})
tatkalbook.then((message)=>{
    console.log("Thanks for booking");
})
.catch((error)=>{
    console.log("Btter luck next time ")
})
