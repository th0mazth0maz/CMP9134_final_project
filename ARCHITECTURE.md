<h5>ARCHITECTURE</h5>

<p>Model-View-Controller (MVC) is utilised as the architecture pattern for this project. MVC is a software architecture pattern that seperates the application into the following three components:</p>
<ul>Model: Represents the data, managing the data,rules and logic for the application. ... will act as the Model for this application.</ul>
<ul>View: Represents the user interface, displaying data. HTML templates will act as the View for this application.</ul>
<ul>Controller: An intermediary between View and Controller, receiving user input, processing it, and returning output display in View. Flask will act as Controller for this application.</ul>

<p>Singleton design is utilised in this application for the RobotClient.py. Singleton has the following pros:</p>
<ul>Single Instance: Ensures class only has a single instance, e.g., single instance of robotconnection.</ul>
<ul>Global Access: Provides global point of access to instance, enabling easy interactions with the instance of robotconnection.</ul>
<ul>Lazy Initialization: Instance is only instantiated when it is requested for the first time. Helpful when the creation of an object is expensive.</ul>