# Smart Todo - Setup Instructions
 Requirements: Python, Node, LM Studio

To run the server:  
navigate into `smart_todo_server` directory: [cd smart_todo_server]  
initialize virtual environment: [python -m venv env]  
activate virtual environment (Windows: [venv_name\Scripts\activate], Mac: [source venv_name/bin/activate])  
install dependencies using [pip install -r requirements.txt]  
navigate into the `smart_todo` project: [cd smart_todo]  
look for the settings file and change the DATABASES configuration to your local or remote database  
navigate out of `smart_todo` folder  
run make migration: [python manage.py makemigrations todo]  
run migrations: [python manage.py migrate]  
navigate into the `todo` project folder: [cd todo]  
look for the `aiAnalyzer` file  
on line 8 is a base URL configuration for LM Studio, change this to desired base URL  
move out of `todo` folder  
run application: [python manage.py runserver]  

To run frontend:  
move into the `smart-todo-ui` folder: [cd smart-todo-ui]  
run [npm install]  
run [npm run dev]  
to change base URL of the project:  
navigate to `request` folder in `smart-todo-ui` folder: [cd request]  
in the `index.ts` file, change the base URL of the Axios instance to desired URL
