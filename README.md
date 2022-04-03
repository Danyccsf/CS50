
Tested

Overview

This project is a web application based on lessons of the course 
that let users to choose a test from a general test list or from a test category. 
Each test has a level, duration and a minimum score to pass it. 
After the user submit its answers, the test results are going to be displayed. 
Additionally, the users can access to a Test factory section 
where they can create new categories, tests, questions and answers 
that are going to be included in the Test list. 

This web application is according to the requirements of distinctiveness and complexity, 
because of the following reasons:
-	It is distinct from other projects in the course because this is Test or quiz web application 
	(it is not a social network, not Pizza project or not e-commerce site).
-	It has more than one Django model at the backend distributed in 3 apps:
	o	In the quiz app: User, Category, Quizlist and Specific models
	o	In the question app: Question and Answer models
	o	In the result app: Result model
-	It utilizes JavaScript at the frontend as we can see in the files index.js and quiz.js 
	that let run the Tests and display the results.
-	This is a mobile responsive web application.

How to run the application
-	In the terminal enter to capstone directory: cd capstone
-	In capstone directory enter: python manage.py runserver 
-	In the navigator, enter 127.0.0.1:8000 to run the application.

Menu Options
•	Register, this option let the user enter its username, email, password and confirm the password.
•	Log In, this option let the user log in entering its username and password.
•	Log Out, this option let the user to end access to the website.

This application requires that the user register first and then sign up to access to the Test list, Categories and Test Factory options. 
Register, Log In and Log Out had already been developed in other projects of the course.

•	Test List
In Test List section we can find the list with the available tests to start. 
The name, category, author and a picture related to each test are going to be displayed.
As soon as the user selects a test name, a modal window appears showing the information related of the specific selected test:
-	level (easy, medium and hard)
-	number of questions 
-	score to pass (in percentage)
-	time (duration of test in minutes)
-	Back button
-	Start button
Pressing the Start button the test starts and the following fields are shown:
-	title
-	score to pass
-	back button 
-	timer
-	the questions and their respective answers
As soon as the user answer the test and press submit, the form get submitted, 
the timer is stopped and the program displays the Results Page:
-	Passed! (or Failed) 
-	Result in percent
-	The questions answered correctly are listed out on the green background 
-	In the red background we see the answers that we didn't answer or did incorrectly
If the user had not pressed submit, when the time expires, the form gets submitted 
and the timer is reset.

•	Categories
In this section, the user can visualize the available category names and their respective image. By clicking in one of these category names, a new page is displayed with the specific category name selected showing the test lists corresponding to that category name. In this specific category page, 
the user can also click in one of the test names to start the selected test.

•	Test Factory
In this section, the user can select one of the following options: 
- Create a Category. By clicking in this link, a page is displayed where the user can write a name for a new category and optionally attach an image related to the category. 
After submit this data, the categories page is loaded so the user can verify the addition of the new category.
- Create a Test. Selecting this, the user can create a new test, 
setting its specifications: title, level, number of questions, time, score to pass 
and optionally adding a picture related to the specific test.
- Create questions. By clicking in this link, the user can create questions for a test, 
selecting the corresponding test and writing a question for it.
- Create answers. Selecting this, the user can create answer for a question, 
selecting the corresponding question, writing an answer for it, and checking the box if the answer is correct.

Additional Information
In this project there is a superuser to log in to the admin Django app. 
The actual information of superuser is the following:
superuser: Danyvalcal
key: qatar2022
The superuser can create and or edit categories, test, questions and answers in the Django administration.

In the Test Factory section, users are allowed to create but no edit categories, tests, questions and answers. 
The edit mode for these fields is available only for the superuser in the Django Admin app.

Application Files 
-	images folder: is the route to load/save the images of the project.
-	settings.py
It has registered in in the installed apps section the 3 applications of the project: quiz, question, result.

Quiz app files:
templates folder: contains the html files of the application.
-	layout.html 
This page contains required meta tags for a character encoding 
and to fit device for mobile responsive. 
There is a bootstrap CSS, jquery, and javascript section.
It also contains the menu of the app with the options: 
Test List, Categories, Test Factory, Log Out, Log In and Register. 
It has the block scripts, block title and block body for template inheritance purposes.
-	Index.html
This page contains the script section to link the app with javascript file index.js. 
If the user is log in, this page displays the test list, 
if there is no list, display a message “No test available”, else display “Click on a test name to start”. 
It contains a modal bootstrap button to show the test information before start the test. 
To display the test list, it iterates through the variable quizlist 
showing their respective names, images, categories and authors.
-	Quizlist.html
This page shows the information of a particular Test: text(name), image, 
and form containing the information and details (author and category).
-	Category.html
If the user is log in, this page displays the category list. 
If there is no category, it displays a message “No Category available”, 
else displays “Click on a Category name to view its tests”. 
To display the category list, it iterates through the variable category showing their respective names and images.
-	Specific.html
Similar to Index.html, this page contains the script section to link the app with javascript file index.js. 
If the user is log in, this page displays the test list, If there is no list, display a message “No test available”, 
else display “Click on a test name to start”. 
The page contains a modal bootstrap button to present the test information before start the test. 
To display the test list, it iterates through the variable quizlist showing their respective names, images, categories and authors.
-	Quiz.html
This page contains the script section to link the app with javascript file quiz.js. 
It displays the text (name of the test) and the score in percentage to pass the test. 
On the left side there is the time remaining title with the id of timer-box to be referenced by quiz.js. 
It shows the form for submitting questions and answers referenced by its id quiz-form 
and the id quiz-box with the buttons Go back and Submit. 
Finally, there is the ids of score-box and result-box to be referenced by quiz.js.
-	Testfactory.html
If the user is log in, the title Test Factoy is displayed 
and the alert “Click on the respective names to crate your own Categories,Tests, Questions and Answers”. 
This page shows the links for Create a New Category, Create a New Test, Create New Questions and Create New Answers.
-	Createcategory.html
This page let the user enter the category name and attach an image related to that category to create a new category. There is a button to submit the category form. 
-	Createlist.html
This page let the user enter the test name, choose the corresponding category, 
attach an image related to that test, introduce the number of questions, the time or duration, the score required to pass and the level of difficulty to create a new test. There is a button to submit the test form. 
-	Createquestion.html
This page let the user enter a question name and select the test that is going to be related to that question. 
There is a button to submit the question form. 
-	Createanswer.html
This page let the user enter an answer name and select the question that is going to be related to that answer. 
There is a button to submit the answer form. 
-	Login in.html
This page let the user enter its username and password to log in in the web application.
-	Register.html
This page let the user to register a username, email address, password and confirm password for logging in.

static folder:

-	index,js
This file stores an array of link buttons referenced by modal-buttons.
It also, displays the content in the modal. The id is the same as the modal button
Then it Grabs the start button.
Next, it defines an url to store as windows location reference.
There is a Function to display the modal. Get the attributes of the button: 
pk, name, number of questions, level of difficulty, score to pass and time.
inner html of the modal body is the name of the button
With the start-button, we add an event listener to the click event.
Finally, we add the url to the window location. 

-	quiz.js
This file, first Gets the url of the Test.
Then it Grabs the test, score, result and timer boxes defined in quiz.html.
There is a flag initialize to false to control the timer.
After that, it enables the timer for the success function. 
If the time lenght is less than 2, it adds a 0 to the front of the time. 
Otherwise, it adds the time to the front of the time.
Then it Grabs the minutes, sets the seconds to 60 and creates the variables for the seconds and the minutes.
Next, it creates a setInterval function to run every second. 
If the seconds are less than 0, set the seconds to 59 and decrement the minutes. 
If the minutes length are less than 2, it adds a 0 to the front of the minutes. 
Otherwise, it adds the minutes to the front of the minutes. 
If the seconds length are less than 2, it adds a 0 to the front of the seconds. 
Otherwise, it adds the seconds to the front of the seconds. 
If the flag is true, meaning the data was sent by user, it clears the timer.
If the time is expired, it resets the timer box to 00:00, sets the timeout, 
clear the timer, alerts the user, send the data and set the timeout to run after 0.5 seconds.
It sets the timer to display the minutes and seconds. 
It sets the timer to run every second (1000 milliseconds).
Then it creates a function to get the data from the server using ajax. 
First, it sets the data to the response data. Then it Grabs an element from the data looping through the data. 
question is the key and answers is the value. Next, it adds the question to the quiz box. 
It grabs a single answer from the answers array and it adds the answer to the quiz box and their labels. 
Finally, it enables the timer.
After that it Grabs the quiz form and grab the csrf token.
Next, it sends the data function, 
creating and an array of the elements to grabbing all the answers, 
creating an empty dictionary for the data, setting the csrf token to the data dictionary 
and looping through the elements for grabbing the answers. 
If the element is checked, it sets the name (question) to the value (answer). 
Otherwise, set the name to an empty string. 
It also implements an Ajax method to send the data to the server, setting the results to the response results, 
checking the response and setting the score box to the results 
and looping through the results. 
It Creates a div for the result 
and loops through the question (key) and resp (value) of the result. 
Then it adds the question to the div, 
creates a container class for the result and adds the question to the div. 
If the resp is no answered, add it and bg-danger class to the div. 
Otherwise, it saves the answer selected and the answer. 
If the answer is correct, it adds it and sets the bg-success class to the div. 
Otherwise, it adds the correct answer, 
the bg-danger and the answer selected to the div. 
Then Append the result div to the result box
Finally, it adds the event listener to the quiz form. 
It prevents the default behavior of the form, 
sends the data and changes the value of flag to true to stop the timer,

-	style.css 
.hide class is used to hide the question during the countdown.

Quiz app files
-	Models.py
There are 4 models: 
o	User, 
o	Category, with its fiels: category and catimage
o	Quizlist, with its fieds: text, category, author, image, num_questions, time, pass_score and level.
This model has a function get_question where the order of the questions is randomized. 
The limit of questions is the number of questions.
	There are also levels of difficulty: easy, medium and hard.
o	Specific, with its fields: category and quizlist.

-	admin.py
This section registers User, Quizlist and Category for the Django Admin App.
-	Forms.py
There are two classes with their respective widgets:
o	QuizlistForm for Quislist model
	Fields: category, image, num_questions, time, pass_score, level
o	CategoryForm for Category model
	Fields: category, catimage

-	urls.py 
Views for the routes: index, login, logout, register, quizlist, category, createlist, createcategory, createquestion, 
createanswer, specific, quiz_view, quizdata_view, savequiz_view and testfactory.
Here we have the settings for the static files in the url patterns
-	views.py
The functions that this file includes are:
-	index
This function renders index.html to display the list of test.
-	login_view
This function check the authentication of the user rendering the index page if the authentication is successful 
or otherwise rendering back the login.html.
-	logout_view
This function renders the index.html page to log out.
-	register
This function let the user to register his username, password and confirm this password to render the index.html page. 
If the user already exists, an error message will be displayed and the register.html page is render again.

-	createlist
This function let the user to fill the QuizListForm, rendering then the index.html page. 
Otherwise, it renders the createlist.html page.
-	Createquestion
This function let the user to fill the QuestionForm, rendering then the testfactory.html page. 
Otherwise, it renders the createquestion.html page.
-	Createanswer
This function let the user to fill the AnswerForm, rendering then the testfactory.html page. 
Otherwise, it renders the createanswer.html page.
-	Activatelist
This function is for displaying the Test list, rendering the quizlist.html page.
-	Testfactory
This function returns the testfactory.html page,
-	quiz_view
This function gets the quizlist objects and render the quiz.html page.
-	quizdata_view
This function creates an empty questions list and for each question in the question for this test 
creates an empty dictionary for answers. 
Then for each answer in the answers for this question appends answer to answers list 
and the append a question and assign it a list of answers. 
Finally it returns a json response with the question list and the time limit.
-	savequiz_view
Using an ajax request, this function create a list to store questions and get POST data. 
Then it converts query dict in an ordinary dict and remove csrfmiddlewaretoken from POST data. 
Next, For each key in POST data_, prints key, gets the Question object 
and append the Question object to questions list. 
Then get the user and the the test object (quizlist), initializes score, sets the percentage factor, 
lists to store results and initializes the correct answer. 
Next, for each question in question list gets the answer selected by the user. 
If answer_selected is not empty, gets all answers for this question. 
For each answer in questions_answers list, 
if the answer is equal to the answer selected by the user 
and if the answer is correct, adds 1 to score and assigns it to correct_answer. 
Otherwise, if the answer is correct, assign it to correct_answer. 
Then appends a key question and assigns it the value of the list of answers. 
Otherwise if answer selected is empty append a key question 
and assign it the value of 'No answer selected'.
Finally this method calculates score and percentage 
and creates a Result object with arguments user, quiz, score. 
-	Category
This function returns the category.html page.
-	Createcategory
This function let the user to fill the CategoryForm, 
rendering then the category.html page. 
Otherwise, it renders the createcategory.html page.
-	specific
This function, gets the specific and quizlist objects and returns the specific.html page.

Question app files
-	admin.py
In this file, AnsweInLine is a TabularInline class to display the Answer model.
QuestionAdmin is a ModelAdmin class to display questions in the admin page.
inlines is used to store the [AnswerInLine] which is a list of classes that are used to display answers.
Finally, it registers the Question and Answer models in the admin page.
-	models.py
There are 2 models: 
o	Question, with its fieds: text, quizlist, and date_created.
get_answers method returns a list of Answer objects associated with the Question object.
answer_set.all( ) is a reverse relationship of the Answer model
The general rule is a lowercase version of the model name, followed by "_set. 
It returns the answers in randomize order.
o	Answer, with its fields: text, is_correct, question and date_created.

-	forms.py
There are two classes with their respective widgets:
o	QuestionForm for Question model
	Fields: category, text, quizlist
o	AnswerForm for Answer model
	Fields: text, is_correct, question

Result app files
-	admin.py
In this file it is registered the Result model.
-	models.py
There are one model: 
o	Result, with its fieds: quizlist, user and score.

*******************************
Author: Dany Valverde
CS50’s Web Programming with Python and JavaScript