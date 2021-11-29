document.addEventListener('DOMContentLoaded', function() {

    // Use buttons to toggle between views
    document.querySelector('#inbox').addEventListener('click', () => load_mailbox('inbox'));
    document.querySelector('#sent').addEventListener('click', () => load_mailbox('sent'));
    document.querySelector('#archived').addEventListener('click', () => load_mailbox('archive'));
    document.querySelector('#compose').addEventListener('click', compose_email);

    // (Send Mail) When a user click the submit button, we call the function compose_submit
    document.querySelector('#compose-form').onsubmit = send_email;
    
    // By default, load the inbox
    load_mailbox('inbox');
});

function compose_email() {

    // (Send Mail) Show compose view and hide other views
    document.querySelector('#emails-view').style.display = 'none';
    document.querySelector('#email-detail').style.display = 'none';
    document.querySelector('#compose-view').style.display = 'block';

    // Clear out composition fields
    document.querySelector('#compose-recipients').value = '';
    document.querySelector('#compose-subject').value = '';
    document.querySelector('#compose-body').value = '';
}

// (Send Mail) Function for submitting the email
function send_email() {
    // Get the values from the user's input
    const compose_recipients = document.querySelector('#compose-recipients').value;
    const compose_subject = document.querySelector('#compose-subject').value;
    const compose_body = document.querySelector('#compose-body').value;
    
    // Send a POST request to /emails route passing in its values
    fetch('/emails', {
        method: 'POST',
        body: JSON.stringify({
            recipients: compose_recipients,
            subject: compose_subject,
            body: compose_body
        })
    })

    // Capture the json of the response in the variable result
    .then(response => response.json())
    .then(result => {
            // (Send Mail) Load the user's sent mailbox
            load_mailbox('sent');
        });
    // This avoid the page to reload the inbox
    return false;
}

// (Mailbox) Query the API for the latest emails in the mailbox
function load_mailbox(mailbox) {
    
    fetch(`/emails/${mailbox}`)
        .then(response => response.json())
        .then(emails => {
            // (Mailbox) Print emails
            console.log(emails)
            // iterates over emails
            for (let i of Object.keys(emails)) {
                const elem_email = document.createElement('div');
                elem_email.classList.add('email');

                // Once the email has been clicked on, you should mark the email as read
                if (emails[i].read) {
                    elem_email.classList.add('is_read');
                }
                elem_email.innerHTML = `
                    <div>Subject: ${emails[i].subject}</div>
                    <div>Sender: ${emails[i].sender}</div>
                    <div>Date: ${emails[i].timestamp}</div>
                `;
                elem_email.addEventListener('click', () => load_email(emails[i].id, mailbox));

                // Add emails to the view
                document.querySelector('#emails-view').append(elem_email);
            };
        });

    // Show emails view and hide other views
    document.querySelector('#emails-view').style.display = 'block';
    document.querySelector('#compose-view').style.display = 'none';
    document.querySelector('#email-detail').style.display = 'none';

    // Show the mailbox name
    document.querySelector('#emails-view').innerHTML = `<h3>${mailbox.charAt(0).toUpperCase() + mailbox.slice(1)}</h3>`;
}

// (View Email)
function load_email(email_id, mailbox) {
    // this flag is going to be enabled if the mailbox parameter is sent
    let param = false;
    console.log(mailbox)

    if (mailbox === "sent"){
        param = true;
    }
    
    document.querySelector('#email-detail').style.display = 'block';
    document.querySelector('#emails-view').style.display = 'none';

    // send a PUT request to update whether an email is read or not
    fetch(`/emails/${email_id}`, {
        method: 'PUT',
        body: JSON.stringify({
                read: true
        })
    })

    // Application should show the email’s sender, recipients, subject, timestamp, and body
    // Includes two buttons: archive and unarchive
    fetch(`/emails/${email_id}`)
        .then(response => response.json())
        .then(email => {
            console.log(email);
            document.querySelector('#email-detail').innerHTML = `
            <div>From: ${email.sender}</div>
            <div>To: ${email.recipients}</div>
            <div>Subject: ${email.subject}</div>
            <div>Timestamp: ${email.timestamp}</div>            
            
            <div class="email-buttons">
                <button class="btn-email" id="reply">Reply</button>
                <button class="btn-email" id="archive">${email["archived"] ? "Unarchive" : "Archive"}</button>
            </div>
            <hr>
            <div>
                ${email.body}
            </div>
          `;
          console.log(param)
            // If the email is sent
            if (param) {
                document.querySelector('.email-buttons').style.display = 'none';
            }
            document.querySelector('#archive').addEventListener('click', () => {

                // PUT request to mark an email as archived or unarchived
                fetch(`/emails/${email_id}`, {
                    method: 'PUT',
                    body: JSON.stringify({
                        archived: !email.archived
                    })
                })
                    // Once an email has been archived or unarchived, load the user’s inbox
                    .then(email => {
                        load_mailbox('inbox');
                    });
            })
            document.querySelector('#reply').addEventListener('click', () => {

            document.querySelector('#emails-view').style.display = 'none';
            document.querySelector('#compose-view').style.display = 'block';
            document.querySelector('#email-detail').style.display = 'none';

            document.querySelector('#compose-recipients').value = email.sender;
            
            // (Reply) to an email
            console.log(email.subject.slice(0,3))
            console.log(email.subject.slice(0,3) != "Re:")

            if (email.subject.slice(0,3) != "Re:") {
                document.querySelector('#compose-subject').value = "Re:" + email.subject;
                }
            else {
                document.querySelector('#compose-subject').value = email.subject;
            }
            document.querySelector('#compose-body').value = `On ${email.timestamp} ${email.sender} wrote:\n${email.body}\n\n`;
        })
    })
}