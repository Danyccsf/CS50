//*Set the last form that was displayed to null.
var lastform = null; 

//*Hides the form that is passed to the function.
document.addEventListener('DOMContentLoaded', function () {

    //Add the likeDislike() function call to the heart's onclick method
    document.querySelectorAll('.fa-heart').forEach(div => {
        div.onclick = function () {
            likeDislike(this);
        };
    });
    
    //Intercepts the submit of the post change form and sends an asynchronous request via javascript.
    document.querySelectorAll("[id^='frm_edit_']").forEach(form => {
        //*The onsubmit event is triggered when the form is submitted.
        form.onsubmit = function (e) { 
            //*Prevents the default form submission.
            e.preventDefault();
            //*Hides the buttons div.
            this.querySelector('#div_buttons').style.display = "none";

            //*If the form has an alert message, remove it.
            if (this.querySelector('#alert_message') != null) {
                this.querySelector('#alert_message').remove();
            }
            //*Gets the alert div for the post.
            let alert = this.querySelector('#post_text_alert_' + this.dataset.id);

            //*Gets the textarea input.
            let input = this.querySelector('div>textarea');

            //*If the input is empty, display an error message.
            if (input.value.trim().length == 0) {
                alertMessage({
                    'error': 'This field is required.'
                }, alert, this.dataset.id);
                
                //*Display the buttons div and return.
                this.querySelector('#div_buttons').style.display = "";
                return 0;
            }
            //*Serialize the form data.
            var formData = $(this).serialize();

            //*Get the csrf token.
            let csrftoken = this.querySelector("input[name='csrfmiddlewaretoken']").value;

            //*Send the request.
            fetch(`/editpost/${this.dataset.id}`, {
                    //*Set the request method to POST.
                    method: 'POST',
                    //*Set the request headers.
                    headers: {
                        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                        'Content-Type': 'application/x-www-form-urlencoded',
                        "X-CSRFToken": csrftoken
                    }, 
                    body: formData
                })
                //*If the request is successful, get and display the response.
                .then(response => response.json())
                .then(data => {
                    alertMessage(data, alert, this.dataset.id);
                    //*Display the buttons div.
                    this.querySelector('#div_buttons').style.display = "";
                }).catch((error) => {
                    alertMessage({
                        //*If the request fails, display an error message.
                        'error': error.message
                    }, alert, this.dataset.id);
                    //*Display the buttons div.
                    this.querySelector('#div_buttons').style.display = "";
                });
        }
    });

    //Displays the post editing form after clicking the edit link.
    document.querySelectorAll("[id^='edit_link_']").forEach(a => {
        //*The onclick event is triggered when the element is clicked.
        a.onclick = function () { 
            //*If the last form was displayed, hide it.
            if (lastform != null) {
                hideForm(lastform);
            }
            //*Set the last form to the current form.
            lastform = this; 
            //*Get the post text div and the form.
            let p = document.querySelector('#post_text_' + this.dataset.id); 
            let form = document.querySelector('#frm_edit_' + this.dataset.id);
            //*Hide the post text div.
            p.style.display = 'none'; 
            //*Set the form's textarea to the post text and display the form.
            form.querySelector('#id_edit_text').value = p.innerHTML; 
            form.style.display = ''; 
        };
    });

    //Close the post editing form by clicking the close button.
    document.querySelectorAll("[id^='btn_close_']").forEach(a => {
        a.onclick = function () { 
            hideForm(this);
        };
    });

    //*If the user clicks outside of the form, hide the form.
    if (document.getElementById("btnfollow")) {
        document.querySelector('#btnfollow').addEventListener("click", function (event) {
            //Send the request.
            fetch(`/follow/${this.dataset.id}`)
                //*If the request is successful, get and display the response.
                .then(response => response.json()) 
                .then(data => {
                    document.querySelector('#sp_followers').innerHTML = data.totalfollowers;
                    //*If the user is following the user, change the button text to "Following" 
                    //*and the button class to "btn-primary".
                    if (data.result == "follow") {
                        this.innerHTML = "Following"; 
                        this.className = "btn btn-primary";
                    //*Otherwise, change the button text to "Follow" 
                    //*and the button class to "btn-outline-primary".
                    } else {
                        this.innerHTML = "Follow"; //*.
                        this.className = "btn btn-outline-primary";
                    }
                });
        })

        //Displays the text "Unfollow" on the Following button when passing the mouse.
        document.querySelector('#btnfollow').addEventListener("mouseover", function (event) {
            if (this.className == "btn btn-primary") {
                this.innerHTML = "Unfollow"
            }
        });

        //Displays the text "Following" on the Following button when removing the mouse.
        document.querySelector('#btnfollow').addEventListener("mouseleave", function (event) {
            if (this.className == "btn btn-primary") {
                this.innerHTML = "Following"
            }
        });
    }

    //It receives an element and makes the asynchronous call of the like method.
    async function likeDislike(element) {
        await fetch(`/like/${element.dataset.id}`)  
            //*If the request is successful, the response is converted to JSON and processed.
            .then(response => response.json()) 
            .then(data => { 
                //*Change the button class and the number of likes.
                element.className = data.css_class; 
                element.querySelector('small').innerHTML = data.totallikes; 
            });
    }

    //Receive an element and hide the post editing form.
    function hideForm(element) {
        //*Get the post text div and the form.
        let p = document.querySelector('#post_text_' + element.dataset.id); 
        let form = document.querySelector('#frm_edit_' + element.dataset.id); 

        //*Display the post text div, set the form's textarea to the post text and hide the form.
        p.style.display = '';   
        form.querySelector('#id_edit_text').value = p.innerHTML; 
        form.style.display = 'none';    
    }

    //Displays the alert message according to the return (success or error).
    function alertMessage(data, alert, id) {
        //*Create a div element and set the success flag to false.
        let div = document.createElement('div'); 
        let sucess = false; 
        
        //*Set the div's role to alert and the div's id to alert_message.
        div.setAttribute('role', 'alert'); 
        div.setAttribute('id', 'alert_message'); 

        //*If the request was successful, display the success message.
        if (document.getElementById('alert_message') == null) {
            //*If the request failed, if it is related to the post text, join the error messages. 
            if (data.error) { 
                if (data.error.id_edit_text) {
                    div.innerHTML = data.error.id_edit_text.join(); 
                //*Otherwise, display the error message.
                } else {
                    div.innerHTML = data.error;
                }
                
                //*Set the div's class to alert-danger.
                div.className = 'alert alert-dismissible fade alert-danger in show';
            
            //*Otherwise, set the success flag to true, the post text, the div's text and the div's class.
            } else {
                sucess = true;
                document.querySelector('#post_text_' + id).innerHTML = data.text;
                div.innerHTML = "Post changed successfully!"; 
                div.className = 'alert alert-dismissible fade alert-success in show';
            }
        }

        //*Append the div to the alert div.
        alert.appendChild(div); 
        
        //*Store the alert div in a variable.
        var alert_message = document.getElementById('alert_message');  
        
        //*Set the alert div's timeout to 3 seconds.
        setTimeout(function () { 
            //*If the div is not null, fade out the div and remove it.
            if (alert_message != null) { 
                $(alert_message).fadeOut("fast"); 
                alert_message.remove(); 
                
                //*If the request was successful, hide the form and display the post text.
                if (sucess) { 
                    document.querySelector('#frm_edit_' + id).style.display = 'none'; 
                    document.querySelector('#post_text_' + id).style.display = ''; 
                }
            }
        }, 1000);
    }
});