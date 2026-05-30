"""
faqs.py - Tech FAQ knowledge base for the chatbot.
Add or update questions and answers here to extend the bot.
"""

FAQ_DATA = {
    "What is Python?": (
        "Python is a high-level, interpreted programming language known for its simplicity "
        "and readability. It supports multiple paradigms including object-oriented, functional, "
        "and procedural programming."
    ),
    "What is OOP?": (
        "Object-Oriented Programming (OOP) is a paradigm that organizes code into objects — "
        "instances of classes that bundle data (attributes) and behavior (methods). "
        "Core principles: Encapsulation, Inheritance, Polymorphism, Abstraction."
    ),
    "What is a REST API?": (
        "A REST API (Representational State Transfer) is an architectural style for building "
        "web services. It uses HTTP methods (GET, POST, PUT, DELETE) to communicate between "
        "client and server using standard URLs and JSON/XML responses."
    ),
    "What is Git?": (
        "Git is a distributed version control system that tracks changes in source code. "
        "It allows multiple developers to collaborate, manage branches, and maintain a full "
        "history of changes."
    ),
    "What is a database?": (
        "A database is an organized collection of structured data stored electronically. "
        "Common types include relational (SQL) databases like MySQL/PostgreSQL and "
        "NoSQL databases like MongoDB."
    ),
    "What is machine learning?": (
        "Machine Learning is a subset of AI where systems learn from data to improve "
        "performance without being explicitly programmed. Key types: supervised learning, "
        "unsupervised learning, and reinforcement learning."
    ),
    "What is cloud computing?": (
        "Cloud computing delivers computing services (servers, storage, databases, networking, "
        "software) over the internet. Major providers: AWS, Azure, Google Cloud."
    ),
    "What is an algorithm?": (
        "An algorithm is a step-by-step procedure for solving a problem. It takes an input, "
        "processes it through defined steps, and produces an output. Algorithms are evaluated "
        "on time complexity (Big O) and space complexity."
    ),
    "What is recursion?": (
        "Recursion is when a function calls itself to solve smaller instances of a problem. "
        "It requires a base case to prevent infinite calls. "
        "Classic example: factorial(n) = n * factorial(n-1)."
    ),
    "What is Docker?": (
        "Docker is a platform for containerizing applications — packaging code with all its "
        "dependencies so it runs consistently across different environments."
    ),
    "What is Agile?": (
        "Agile is an iterative software development methodology focused on collaboration, "
        "flexibility, and delivering working software in short cycles called sprints. "
        "Common frameworks: Scrum and Kanban."
    ),
    "What is debugging?": (
        "Debugging is the process of identifying, analyzing, and fixing bugs or errors in code. "
        "Common tools: print statements, breakpoints, logging, and IDE debuggers like pdb."
    ),
    "What is version control?": (
        "Version control tracks and manages changes to source code over time. It lets teams "
        "collaborate, revert to previous versions, and manage multiple code branches simultaneously. "
        "Git is the most widely used version control system."
    ),
    "What is a compiler?": (
        "A compiler is a program that translates source code written in a high-level language "
        "(like C++) into machine code that the computer can execute directly. "
        "Python uses an interpreter instead of a compiler."
    ),
    "What is an API?": (
        "An API (Application Programming Interface) is a set of rules and protocols that allows "
        "different software applications to communicate with each other. "
        "It defines the methods and data formats for interaction."
    ),
    "What is data structure?": (
        "A data structure is a way of organizing and storing data in a computer so it can be "
        "accessed and modified efficiently. Common examples: arrays, linked lists, stacks, "
        "queues, trees, and hash tables."
    ),
    "What is a framework?": (
        "A framework is a pre-built set of tools, libraries, and conventions that provides a "
        "foundation for building applications. Examples: Django/Flask for Python web apps, "
        "React for frontend, TensorFlow for ML."
    ),
    "What is SQL?": (
        "SQL (Structured Query Language) is the standard language for managing and querying "
        "relational databases. It supports operations like SELECT, INSERT, UPDATE, DELETE, "
        "and JOIN to interact with structured data."
    ),
    "What is a variable?": (
        "A variable is a named storage location in memory that holds a value. "
        "In Python, variables are dynamically typed — you don't need to declare the type. "
        "Example: name = 'Ritika', age = 22."
    ),
    "What is a class?": (
        "A class is a blueprint for creating objects in OOP. It defines the attributes (data) "
        "and methods (functions) that its objects will have. "
        "Example: class Dog: defines a Dog with attributes like name and methods like bark()."
    ),
}
