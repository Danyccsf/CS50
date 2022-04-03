// Array of link buttons
const modalBtns = [...document.getElementsByClassName('modal-button')]

// Display the content in the modal. The id is the same as the modal button
const modalBody = document.getElementById('modal-body-confirm')

// Grab the start button
const startBtn = document.getElementById('start-button')

// url to store as windows location reference
const url = window.location.href
console.log(url)

// Function to display the modal
modalBtns.forEach(modalBtn => modalBtn.addEventListener('click', () => { 
    
    // Get the attributes of the button
    const pk = modalBtn.getAttribute('data-pk')              
    console.log(pk)                                       
    const name = modalBtn.getAttribute('data-quiz')    
    const numquestions = modalBtn.getAttribute('data-question')  
    const level = modalBtn.getAttribute('data-level')        
    const scoretopass = modalBtn.getAttribute('data-pass')   
    const time = modalBtn.getAttribute('data-time')     
    
    // inner html of the modal body is the name of the button
    modalBody.innerHTML = `<div class="h5 mb-3">"<b>${name}</b>"</div>
        <div class="text-muted">
            <ul>
                <li>Level: <b>${level}</b></li>
                <li>Number of questions: <b>${numquestions}</b></li>
                <li>Score to pass: <b>${scoretopass}%</b></li>
                <li>Time: <b>${time} min</b></li>   
            </ul>
        </div>`   
    
    // With the start-button, we add an event listener to the click event
    startBtn.addEventListener('click', () => {
        console.log(url)                 

        // We add the url to the window location
        if (url.includes('category')) {
            // Change the url to the project main url 
            window.location.href =  `http://127.0.0.1:8000/${pk}/`
        }
        else {
            // redirect to the url with the pk finished with /
            window.location.href = `${url}${pk}/`   
        }    
    })
}))