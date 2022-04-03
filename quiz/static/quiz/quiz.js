// Get the url of the Test   
const url = window.location.href                      

// Grab the test, score, result and timer boxes defined in quiz.html
const quizBox = document.getElementById('quiz-box') 
const scoreBox = document.getElementById('score-box') 
const resultBox = document.getElementById('result-box') 
const timerBox = document.getElementById('timer-box')

// flag to control the timer
flag = false

// Enable the timer for the success function
const enableTimer = (time) => {                         

    // If the time lenght is less than 2, add a 0 to the front of the time
    if (time.toString().length < 2) {                   
        timerBox.innerHTML = `<b>0${time}:00</b>`       
    // Otherwise, add the time to the front of the time 
    } else {
        timerBox.innerHTML = `<b>${time}:00</b>`        
    }

    // Grab the minutes, set the seconds to 60
    // and create the variables for the seconds and the minutes
    let minutes = time - 1                          
    let seconds = 60                                  
    let displaySeconds 
    let dsiplayMinutes
    
    // Create a setInterval function to run every second
    const timer = setInterval(() => {                                   
        seconds--

        // If the seconds are less than 0, set the seconds to 59 and decrement the minutes
        if (seconds < 0) {                              
            seconds = 59                                 
            minutes--                                   
        }

        // If the minutes length are less than 2, add a 0 to the front of the minutes
        if (minutes.toString().length < 2) {            
            dsiplayMinutes = '0' + minutes    
        // Otherwise, add the minutes to the front of the minutes          
        } else {
            dsiplayMinutes = minutes                    
        }

        // If the seconds length are less than 2, add a 0 to the front of the seconds
        if (seconds.toString().length < 2) {            
            displaySeconds = '0' + seconds 
        // Otherwise, add the seconds to the front of the seconds             
        } else {
            displaySeconds = seconds                    
        }

        // If flag is true, meaning the data was sent by user, clear the timer
        if (flag) {
            setTimeout((() => {
                clearInterval(timer)
            }), 500)  
        }

        // If the time is expired, reset the timer box to 00:00        
        if (minutes === 0 && seconds === 0) {                        
            timerBox.innerHTML = "<b>00:00</b>"         

            // Set the timeout, clear the timer, alert the user and send the data
            setTimeout(() => {                           
                clearInterval(timer)                    
                alert('Time is up')                     
                sendData()                              
            // set the timeout to run after 0.5 seconds   
            }, 500)                                      
        }
        // Set the timer to display the minutes and seconds
        timerBox.innerHTML = `<b>${dsiplayMinutes}:${displaySeconds}</b>`

        // Set the timer to run every second (1000 milliseconds)
    }, 1000)
}

// Create a function to get the data from the server
$.ajax({
    type: 'GET',                                        
    url: `${url}data/`,                                  
    success: function(response){                        
        // Set the data to the response data                     
        const data = response.data       // Set the data to the response data               
        
        // Grab an element from the data
        data.forEach(element => {                       
            // Loop through the data. question is the key and answers is the value
            for (const [question, answers] of Object.entries(element))  
            {
                // Add the question to the quiz box
                quizBox.innerHTML += `
                <hr>
                <div class="question">
                    <b><h4>${question}</h4></b>
                </div>` 
                
                // Grab a single answer from the answers array
                answers.forEach(answer => {   
                    
                    // Add the answer to the quiz box and their labels                                  
                    quizBox.innerHTML += `
                    <div>
                        <input type="radio" class="ans" 
                        id="${question}-${answer}" name="${question}" value="${answer}">
                        <label for="${question}"><h5>${answer}</h5></label>
                    </div>`
                })
            }
        }); 
        // Enable the timer
        enableTimer(response.time)
    },
    error: function(error){                             
        console.log(error)                              
    }
})

// Grab the quiz form and grab the csrf token
const quizForm = document.getElementById('quiz-form')   
const csrf = document.getElementsByName('csrfmiddlewaretoken') 

// Send the data function 
const sendData = () => {                                
    // Create an array of the elements to grab all the answers
    const elements = [...document.getElementsByClassName('ans')]  
    // Create an empty dictionary for the data
    const data = {} 
    // Set the csrf token to the data dictionary
    data['csrfmiddlewaretoken'] = csrf[0].value 
    
    // Loop through the elements for grabbing the answers
    elements.forEach(element => {                       
        // If the element is checked, set the name (question) to the value (answer)
        if (element.checked) {               
            data[element.name] = element.value   
        // Otherwise, set the name to an empty string 
        } else {                             
            if (!data[element.name]) {          
                data[element.name] = ''              
            }
        }
    }) 

    // Ajax method to send the data to the server
    $.ajax({
        type: 'POST',                                  
        url: `${url}save/`,                          
        data: data,                                   
        success: function(response){                    
            // Set the results to the response results
            const results = response.results   
            console.log(results)                              
            quizForm.classList.add('hide')  

            // Check the response and set the score box to the results 
            scoreBox.innerHTML = `<h4>
            ${response.passed ? 'Passed! ' : 'Failed :( '} <hr>
            Your result is: ${response.score.toFixed(1)}%</h4>
            <hr>
            `  
            // Loop through the results 
            results.forEach(res => {
                // Create a div for the result
                const resDiv = document.createElement('div')

                // Loop through the question (key) and resp (value) of the result 
                for (const [question, resp] of Object.entries(res)){

                    // Add the question to the div
                    resDiv.innerHTML += question

                    // Create a container class for the result
                    const cont_class = ['container', 'p-3', 'text-light','h5']

                    // Add the container class to the div    
                    resDiv.classList.add(...cont_class)

                    // If the resp is no answered, add it and bg-danger class to the div
                    if (resp == 'No answer selected') {               
                        resDiv.innerHTML += '- No answer selected'        
                        resDiv.classList.add('bg-danger')            
                    } 
                    // Otherwise, save the answer selected and the answer
                    else {
                        const answer = resp['answer_selected']   
                        const correct = resp['correct_answer']   

                        // If the answer is correct, add it and set the bg-success class to the div
                        if (answer == correct) {                
                            resDiv.innerHTML += `<p>Answer selected: ${answer}</p>`   
                            resDiv.classList.add('bg-success')
                        // Otherwise, add the correct answer, the bg-danger 
                        // and the answer selected to the div      
                        } else {                                
                            resDiv.innerHTML += `<p>Correct answer: ${correct}</p>`   
                            resDiv.classList.add('bg-danger')        
                            resDiv.innerHTML += `<p>Answer selected: ${answer}</p>`    
                        }
                    }
                }
                // Append the result div to the result box
                resultBox.append(resDiv)
            })
        },
        error: function(error){                          
            console.log(error)                           
        }
    })       
}

// Add the event listener to the quiz form
quizForm.addEventListener('submit', e=>{   
    // prevent the default behavior of the form.
    e.preventDefault() 
    // Send the data
    sendData()  
    // Change the value of flag to true to stop the timer
    flag = true
})
