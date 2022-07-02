// On load function
window.onload = function() {
    play_music();
    scroll_page();
    sliders();
}

// Function to scroll the page when the mouse is moved
function scroll_page() {
    window.addEventListener("wheel", function(e) {
        // get the wheel movement
        var delta = e.deltaY;
        // if the wheel movement is positive, scroll down
        if (delta > 0) {
            window.scrollBy(0, 150);
        }
        // if the wheel movement is negative, scroll up
        else {
            window.scrollBy(0, -150);
        }
    })  
}

// Function Image sliders to change the image
function sliders() {

     const prev1 = document.querySelector(".prev1");       // previous button
     const next1 = document.querySelector(".next1");       // next button

     const prev2 = document.querySelector(".prev2");
     const next2 = document.querySelector(".next2");
     
     // Get the images
     const slider_content1 = document.querySelectorAll(".slider_content1");
     const slider_content2 = document.querySelectorAll(".slider_content2");  

     // index 1 is a random number between 0 and the length of the images
     let index1 =  Math.floor(Math.random() * slider_content1.length);
     let index2 =  Math.floor(Math.random() * slider_content2.length);                                     
                                        
     // add active class to the image to show it
     const mount1 = () => slider_content1[index1].classList.add("active");
     const mount2 = () => slider_content2[index2].classList.add("active"); 
     
     // remove active class from the image
     const unmount1 = () => slider_content1[index1].classList.remove("active");
     const unmount2 = () => slider_content2[index2].classList.remove("active"); 
     
     // When the next button is clicked remove the active class from the image
     next1.addEventListener("click", () => {  
         unmount1(); 

         // If the last image is clicked, show to the first image
         if (index1 >= slider_content1.length - 1) {   
             index1 = 0; 

         // otherwise show to the next image
         } else {                
             index1++;                    
         }
         mount1();  // add active class to the image                    
     })

     // when the prev button is clicked remove the actual image
     prev1.addEventListener("click", () => {  
         unmount1();  

         // If the first image is clicked, show to the last image
         if (index1 <= 0) {             
             index1 = slider_content1.length - 1; 

         // otherwise show to the previous image
         } else {                    
             index1--;            
         }                   
         mount1(); // add the active class to the image
     })

     mount1();  
 
     next2.addEventListener("click", () => {
         unmount2();
         if (index2 >= slider_content2.length - 1) {
             index2 = 0;
         } else {
             index2++;
         }   
         mount2();
     })
     prev2.addEventListener("click", () => {
         unmount2();
         if (index2 <= 0) {
             index2 = slider_content2.length - 1;
         } else {
             index2--;
         }
         mount2();
     })
     
     mount2();
}


// Function to check the checkbox
function check_me(input_id) { 

    // get remove button
    var btn = document.getElementById("remove_btn");    
    
    // get all checked inputs
    var checked_inputs = document.querySelectorAll("input[type=checkbox]:checked");

    // Check if there is no checked input. lenght is used to get the number of checked inputs 
    if (checked_inputs.length != 0) {    
        
        // change the style of the button and the cursor to pointer
        btn.value = "Remove Cultures";
        btn.style.color = "#FFFFFF";
        btn.style.backgroundColor = "#01A88A"
        btn.style.cursor = "pointer"; 
    }
    // if there is no checked input, change the style of the button and the cursor to default
    else {
        btn.value = "Check Cultures to Remove it";
        btn.style.color = "black";
        btn.style.backgroundColor = "lightgray";
        btn.style.cursor = "default"; 
    }
}

// Mute audio funtion
function mute() {
    // get the audio files by class
    var aud1 = document.querySelectorAll(".music");
    // loop through the audio files
    for (var i = 0; i < aud1.length; i++) {
        // check if the audio is muted
        if (aud1[i].muted == false) {
            // mute the audio
            aud1[i].muted = true;
        } else {
            // unmute the audio
            aud1[i].muted = false;
        }
    }
}


// // Aleatory reproduction of several audio files
function play_music() {
    
    // get the audio files by class
    var aud1 = document.querySelectorAll(".music");

    // get the random number between 1 and the length of the audio files
    var random_number = Math.floor(Math.random() * aud1.length) + 1;

    // call the check_music function
    check_music();
    
    // play the audio file with the random number
    aud1[random_number].play();
    
}

// This function checks if there is any audio reproducing to stop it
function check_music()
{
    // get the audio files by class
    var aud1 = document.querySelectorAll(".music");
    // loop through the audio files
    for (var i = 0; i < aud1.length; i++) {
        // check if the audio is playing
        if (aud1[i].pause() != 0) {
            // stop the audio
            aud1[i].pause();
        }
    }
}



