# ANCIENT PERU
#### Video Demo:  <URL https://www.youtube.com/watch?v=bfBRKimGvdA>
#### **Description:**

#### This CS50 final project is a mobile responsive web application based on lessons of the course using JavaScript, Python, Flask and SQLite in which users can choose from a list of seven outstanding ancient pre-Incas cultures of Peru in order to get the descriptions and pictures about some of their different cultural aspects in a way that they could be compared in pairs.
#### The purpose of this work is to contribute to the learning in a way that can be attractive about the cultures that had been developed before the Inca empire and also influenced on it and in the culture of people in actual Peru and other countries of South America. 
#### The cultures selected are: Chavín, Paracas. Nazca, Mochica, Chimú, Tiahuanaco y Wari, considering aspects like their Date or Period of development, geographical location, Ceramics, Metallurgy, Textiles, Architecture and a free category of Others.

#### This web application uses:
- 	Python at the Backend
- 	JavaScript at the frontend as we can see in the file main.js
- 	Framework: Flask
-	Sqlite database file.

#### The images were found on pages in Google and Wikipedia. The songs used are from YouTube without copyright. The video used in the background is a documentary of RTVE (Spanish TV Radio) get it from YouTube.

**How to run the application**
-	In the terminal enter to project directory: cd project
-	In project directory enter: python app.py
-	In the navigator, enter 127.0.0.1:8000 to run the application.

**Menu Options**
*	**Home**, lets enter to the main section of the web application.
*	**Register**, lets the user enter its username, password and confirm the password.
*	**LogIn**, lets the user log in entering its username and password.
*	**LogOut**, lets the user close the session.
* 	**Play Music Icon**, lets the user play one of the 6 songs of the application
* 	**Mute/Unmute Icon**, let the user mute or unmute a song that is playing

#### This application requires that the user register first and then sign up to access to the Home options. 

*	**Home**
#### In Home section if the user is not logged in, we can find the welcome text and links to log in and register. 
#### If the user is logged in, we can find instructions to start choosing the cultures.
#### On the left of this page, by default there are two cultures randomly displayed to be compared.
#### In case users want to change the cultures, they can check the check-box associated with the culture they want to change and then remove it with the button. 
#### After that, the users can choose from the select button on the left side of page and then using the Add culture button.
#### Only users can access to the next page if two cultures are displayed on the left. Otherwise, an error message is going to be displayed.
#### If the user clicks on the “Continue with theses cultures” button, the page of Date and Location displays.
* 	**Date and Location**
#### In this page there are two columns, one for each culture to be compare. The same structure is going to repeat in the following pages.
#### First there is the Date or Period in which those cultures were developed in a line of time.
#### Then there are a description and a map of their geographical location.
#### There are buttons above and below the page to go back to the home page and to go forward to the Ceramics page.
* 	**Ceramics, Metallurgy, Textiles, Architecture and Others**
#### In these pages there are two columns, one for each culture to be compare. 
#### First, users can find the description of the technics and features they used.
#### Then there are three images that can be sliced as an example of their work.
#### There are buttons above and below these pages to go back to the previous section and to go forward to the next page.

#### Additional Information
#### For testing purposes, the user created is:
#### Username: Danyman
#### Password: 123

**Application Files**
-	**static folder**. Constituted by the following five folders:
	* 	**audio folder**. It contains six mp3 files of Andean instrumental music.
	* 	**css folder**. It contains the main.css file.
			- **main.css file**. It contains the styles of the web application for the buttons, text, labels, images and background.
	* 	**img folder**. It contains 121 files of pictures used in the app to illustrated the 		cultural aspects. There are also the icons for play the musics and for mute/unmute the music.
	* 	**js folder**. It contains the main.js file. 
			- **main.js file**. It contains the code of the application.
			As soon as the page is loaded, the following functions are called:
			- Function to play the music.
			- Function to scroll the page when the mouse wheel is moved.
			- Function to slide the images.
			Other functions:
			- Function to check the check-box.
			- Function to mute and unmute the playing music.
			- Function Play music.
			- Function to Check if music is playing.
	* 	**video folder**. It contains the preinca.mp4 file that is used for the background of the app.
-	**templates folder**. Constituted by the following ten files:
	* 	**layout.html**. This page contains:
- 	#### Required meta tags for a character encoding and to fit device for mobile responsive.
-	#### The bootstrap CSS, and JavaScript section.
-	#### The audio class for the music
-	#### The menu of the app with the options: If the user is unregistered there are: Home, Log In, Register and the icons for play music and mute/unmute. If the user is registered, Log Out are available and the Home page is completelly available.
-	#### It has the block scripts, block title and block body for template inheritance purposes.

	* 	**register.html**. This page contains:
	- #### A section for display an alert message in case of error
	- #### Three forms: one where the user can enter Username, another one for Password an one more to Confirm Password.
	- #### A submit button to send the data to the server.

	* 	**login.html**. This page contains:
	- #### A section for display an alert message in case of error
	- #### Two forms: one where the user can enter Username and another one for Password.
	- #### A submit button to send the data to the server.

	* 	**index.html**. This page contains:
	- #### Two sections: one in case the user is not registered and another one in case the user is registered.
	- #### For unregistered users, there is a Welcome message and a link to register.html and a link to login. 
	- #### For registered users, there are two columns:
	- #### In the first column there is an instructions section
	- #### A scrollable list of the seven cultures that are available to add and a button to add the selected culture. This part uses for loop and Jinja2 to display the cultures.
	- #### A section for displaying an alert message in case of error.
	- #### In the second column is the name of two cultures that the user has added each one with a checkbox so they can be check by the user in order to remove them using the button to remove the checked culture. This part uses for loop and Jinja2 to display the cultures.
	- #### A section for displaying an alert message in case of error.

	* 	**compare_cultures.html**. This page correspond to the Date and Location of cultures. It contains:
	- #### Button Links above and below the page to go the previous and next page.
	- #### Two columns: one for each culture to be compare.
	- #### In each column there is a section with the date or period in which the culture was developed. These descriptions are get them from the cultures.db database file.
	- #### In each column there is a section with a graphic of timeline for the Date and a map for the location.

	* 	**ceramics.html, metallurgy.html, textiles.html, architecture.html and others.html**, these pages have the same structure that contains:
	- #### Button Links above and below the page to go the previous and next page. In others.html, the last button link to the home page.
	- #### Two columns: one for each culture to be compare.
	- #### In each column there is a section with the description of the technics and features used in the culture. These descriptions are get them from the cultures.db database file.
	- #### En each column there is a section with three images that can be sliced as an example of their work.

* **app.py**. This file contains the main code of the application:
	- **route register**: This method get data (username, password and confirm password) from the user and send it to the server. If the data is correct, the user is registered and the user is redirected to the home page. If the data is incorrect, an error message is displayed.
	- **route login**: This method get data (username and password) from the user and send it to the server. If the data is correct, the user is logged in and the user is redirected to the home page. If the data is incorrect, an error message is displayed.
	- **route logout**: This method logout the user and redirect to the home page.
	- **route index**: This method display the home page. It calls the function get_db() to get the data from the database.
	- **route add_cultures**: This method get data (cultures) from the user and if the data is correct, it sends it to the server. If the data is incorrect, an error message is displayed. It makes sure that the number of cultures displayed is two. If the number of cultures is two, it redirects to the next page. Otherwise, it displays an error message.
	- **route remove_cultures**: This check if the user has ckecked any items to remove. If the user has checked any item, and the button delete is pressed, the checked item is removed from the database. If the user has not checked any item, and the button remove is pressed an error message is displayed.
	- **route compare_cultures**:  This method display the page with the Date and Location of cultures. It calls the function get_db() to get the data from the database.
	- **route ceramics, metallurgy, textiles, architecture and others**: These methods display the page with the description of the technics and features used in the culture. It calls the function get_db() to get the data from the database. Users can also slice the three images that corresponds to their respective culture.
	- There are above and below a **link buttons** to go back to the previous page and to go to the next page.
	- **Function get_db**: This function get the data from the database and return it.

* **cultures.db** This sqlite database file contains the data of the cultures in a table with the fields: Data, Location, Ceramics, Metallurgy, Textiles, Architecture and Others. The other table is used to store the data of the users in a table with the fields: Username, Password and Confirm Password.
* **cultures.py** This file contains the code for create the database file with the name of the cultures. The cultures.db file were completed using DBBrowser (SQLite Manager).

* **Registerform.py** This file contains the code for the register form.
* **requirements.py** This file contains the code for the requirements of the application.
* **README.md** This file contains the description of the application.


*******************************
Author: Dany Valverde
CS50’s Intrduction to the Computer Science Course







