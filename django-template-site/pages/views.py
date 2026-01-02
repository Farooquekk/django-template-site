from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request,"pages/home.html")

def about(request):
    return render(request,"pages/about.html")

def articles(request):
    articles = [
    {
        "title": "Django Basics", 
        "author": "Admin",
        "description": "An introduction to the Django framework. Learn about the MVT (Model-View-Template) architecture, how to set up your first project, and the philosophy behind 'The web framework for perfectionists with deadlines'."
    },
    {
        "title": "Templates Explained", 
        "author": "Admin",
        "description": "Deep dive into the Django Template Language (DTL). Learn how to use variables, filters, and tags to create dynamic HTML pages, and understand the power of template inheritance to keep your code DRY."
    },
    {
        "title": "Understanding QuerySets: Filter vs Exclude",
        "author": "Admin",
        "description": "Master the art of database queries without writing SQL. This article explains how to use .filter() to find specific data and .exclude() to remove unwanted results, helping you refine your data retrieval logic effectively."
    },
    {
        "title": "Defining Model Relationships",
        "author": "Admin",
        "description": "Learn how to structure your database by linking tables. We cover ForeignKey for one-to-many links, ManyToManyField for complex associations, and OneToOneField for extending profiles, ensuring your data remains organized."
    },
    {
        "title": "Database Migrations: Best Practices",
        "author": "Admin",
        "description": "Migrations are Django’s way of propagating changes you make to your models into your database schema. Learn how to create, apply, and roll back migrations safely to prevent data loss during development."
    },
    {
        "title": "Using Select Related and Prefetch Related",
        "author": "Admin",
        "description": "Stop the 'N+1 query' performance killer. This guide teaches you how to use join-based lookups and pre-fetching to reduce the number of database hits, making your application significantly faster for the end user."
    },
    {
        "title": "Custom Model Managers",
        "author": "Admin",
        "description": "Add custom functionality to your models by creating your own Managers. Learn how to define reusable query patterns, such as fetching only 'active' or 'published' items, directly through the Model.objects API."
    },
    {
        "title": "Handling Media and Static Files",
        "author": "Admin",
        "description": "Understand the difference between Static files (CSS/JS) and Media files (User uploads). Learn how to configure settings for local development and how to prepare these files for a production environment like AWS S3."
    },
    {
        "title": "Model Inheritance Strategies",
        "author": "Admin",
        "description": "Learn the three ways to share logic between models: Abstract Base Classes, Multi-table inheritance, and Proxy models. This helps you build a cleaner code architecture by reducing repetitive field definitions."
    },
    {
        "title": "Database Constraints and Validations",
        "author": "Admin",
        "description": "Go beyond simple field types by adding unique_together constraints and CheckConstraints. Ensure your data integrity is enforced at the database level so that invalid data never finds its way into your system."
    },
    {
        "title": "Working with Multiple Databases",
        "author": "Admin",
        "description": "Discover how to configure Django to talk to more than one database. This article covers database routing, allowing you to send read queries to one server and write queries to another for high-traffic scaling."
    },
    {
        "title": "The Power of F and Q expressions",
        "author": "Admin",
        "description": "Perform complex queries and atomic updates. Learn how Q objects allow for OR logic in filters and how F expressions let you update database values based on their current state without loading them into memory."
    },
    {
        "title": "Mastering ModelForms",
        "author": "Admin",
        "description": "Automate your form creation process. This tutorial shows you how to bridge the gap between your database models and HTML forms, handling validation and data saving automatically with minimal manual coding."
    },
    {
        "title": "Custom Form Validation",
        "author": "Admin",
        "description": "Learn how to write custom clean() methods to validate user input. Whether you need to check if a username is already taken or ensure two passwords match, this guide covers logic beyond basic field requirements."
    },
    {
        "title": "Dynamic Formsets",
        "author": "Admin",
        "description": "Manage multiple instances of a form on a single page. Perfect for 'Add more' features where users can input multiple items at once, this article explains how to track and save these groups of forms efficiently."
    },
    {
        "title": "Class-Based Views vs Function Views",
        "author": "Admin",
        "description": "End the debate on which view style is better. We analyze the simplicity of Function-Based Views (FBV) and the modularity/reusability of Class-Based Views (CBV) to help you choose the right tool for the job."
    },
    {
        "title": "Generic Editing Views",
        "author": "Admin",
        "description": "Speed up your CRUD (Create, Read, Update, Delete) development. Django provides built-in classes that handle the entire logic of showing a form and saving it, allowing you to build features in minutes."
    },
    {
        "title": "Custom URL Converters",
        "author": "Admin",
        "description": "Go beyond the standard <int:id> patterns. Learn how to create custom URL path converters to handle specific data formats like slugs, UUIDs, or custom date patterns to make your URLs more readable and SEO-friendly."
    },
    {
        "title": "View Decorators for Access Control",
        "author": "Admin",
        "description": "Secure your views using Python decorators. Learn how to use @login_required, @permission_required, and how to write your own custom decorators to restrict page access based on user roles or site conditions."
    },
    {
        "title": "Pagination in Django",
        "author": "Admin",
        "description": "Don't overwhelm your users (or your server) with long lists. Learn how to use Django's Paginator class to split large QuerySets into small, easy-to-navigate pages with 'Next' and 'Previous' functionality."
    },
    {
        "title": "Extending the User Model",
        "author": "Admin",
        "description": "The default Django User model is limited. This guide explains why you should always start with a Custom User model, adding fields like bio, profile pictures, and birthdates right from the start of your project."
    },
    {
        "title": "Social Authentication (OAuth)",
        "author": "Admin",
        "description": "Allow your users to log in via Google, GitHub, or Facebook. We explore the 'django-allauth' package and how to securely manage third-party authentication tokens and user profile creation."
    },
    {
        "title": "Role-Based Access Control (RBAC)",
        "author": "Admin",
        "description": "Organize your users into Groups and assign specific Permissions. This article teaches you how to build a complex permissions system where different staff levels can only see and edit what they are allowed to."
    },
    {
        "title": "Security: CSRF and XSS",
        "author": "Admin",
        "description": "A deep dive into web security. Learn how Django's middleware protects you from Cross-Site Request Forgery and Cross-Site Scripting, and the best practices for keeping your user data safe from hackers."
    },
    {
        "title": "Two-Factor Authentication (2FA)",
        "author": "Admin",
        "description": "Add an essential layer of security. Learn how to integrate TOTP (Time-based One-Time Password) apps like Google Authenticator into your login flow to protect sensitive user accounts and the admin panel."
    },
    {
        "title": "Introduction to Serializers",
        "author": "Admin",
        "description": "The bridge between Python and JSON. In this Django REST Framework (DRF) guide, learn how to transform complex model data into formats suitable for mobile apps and modern JavaScript frontends like React."
    },
    {
        "title": "Building a RESTful API",
        "author": "Admin",
        "description": "Step-by-step instructions on creating API endpoints. Learn how to handle GET, POST, PUT, and DELETE requests using DRF, allowing your Django backend to serve as a powerful data engine for any client."
    },
    {
        "title": "Token-Based Authentication",
        "author": "Admin",
        "description": "Secure your API without using sessions. Learn how to issue and verify digital tokens for mobile apps and stateless clients, ensuring that only authenticated users can access your private data endpoints."
    },
    {
        "title": "ViewSets and Routers",
        "author": "Admin",
        "description": "Clean up your API code. This article explains how DRF ViewSets combine multiple views into a single class and how Routers automatically generate the necessary URL configuration, saving you hours of manual work."
    },
    {
        "title": "API Throttling and Rate Limiting",
        "author": "Admin",
        "description": "Protect your server from bots and abuse. Learn how to set limits on how many requests a user can make per minute or hour, ensuring your API remains stable and available for everyone."
    },
    {
        "title": "Writing Custom Middleware",
        "author": "Admin",
        "description": "Learn how to process every request and response globally. This tutorial shows you how to build middleware for tasks like custom logging, site-wide maintenance modes, or adding custom headers to every response."
    },
    {
        "title": "Using Signals for Decoupled Logic",
        "author": "Admin",
        "description": "Discover the 'Observer' pattern in Django. Learn how to trigger actions—like sending an email or creating a profile—automatically whenever a specific event occurs, like a new user saving their account."
    },
    {
        "title": "The Lifecycle of a Request",
        "author": "Admin",
        "description": "Trace the path of a request from the moment a user clicks a link until the HTML is rendered. Understanding this flow helps you debug complex issues and find the best places to insert your custom logic."
    },
    
    {
        "title": "Logging and Error Monitoring",
        "author": "Admin",
        "description": "Don't wait for users to report bugs. Learn how to configure Django’s logging system and integrate third-party tools like Sentry to get real-time alerts when something goes wrong on your production server."
    },
    {
        "title": "Caching with Redis",
        "author": "Admin",
        "description": "Drastically reduce page load times. This guide explains how to store expensive database results or entire HTML fragments in memory using Redis, making your site feel snappy and highly responsive."
    },
    {
        "title": "Introduction to Celery",
        "author": "Admin",
        "description": "Handle time-consuming tasks in the background. Learn how to offload jobs like sending mass emails or processing images to Celery workers, so your users never have to wait for a spinning loading icon."
    },
    {
        "title": "Scheduling Periodic Tasks",
        "author": "Admin",
        "description": "Automate routine maintenance using Celery Beat. Learn how to schedule tasks to run at specific times, such as generating weekly reports, cleaning up old database logs, or syncing data with external APIs."
    },
    {
        "title": "Async Views and Asyncio",
        "author": "Admin",
        "description": "Unlock the power of asynchronous programming. This article covers how to write non-blocking views in Django to handle many concurrent connections, perfect for real-time features and high-concurrency apps."
    },
    {
        "title": "Unit Testing Models and Views",
        "author": "Admin",
        "description": "Sleep better knowing your code works. Learn how to write automated tests that verify your business logic and ensure that new features don't break existing functionality as your project grows."
    },
    {
        "title": "Mocking External APIs",
        "author": "Admin",
        "description": "Learn how to test features that rely on third-party services like Stripe or Twilio without actually making real network calls. This ensures your tests are fast, reliable, and don't cost you money."
    },
    {
        "title": "Dockerizing Django",
        "author": "Admin",
        "description": "Ensure your app runs the same on every machine. We cover how to create a Dockerfile and docker-compose.yml to package Django, Postgres, and Redis into portable containers for development and production."
    },
    {
        "title": "Environment Variables and Secrets",
        "author": "Admin",
        "description": "Never hard-code your API keys or passwords. Learn the professional way to manage configuration using .env files and environment variables to keep your sensitive credentials out of your Git repository."
    },
    {
        "title": "Full-Text Search with Postgres",
        "author": "Admin",
        "description": "Leverage advanced database features to build a powerful search engine. Learn how to implement 'fuzzy' matching, ranking, and highlighting so your users can find what they are looking for effortlessly."
    },
    {
        "title": "Integrating Tailwind CSS",
        "author": "Admin",
        "description": "Modernize your UI with utility-first CSS. This article shows you how to integrate the Tailwind compiler into your Django project for a fast, modern, and highly customizable frontend design workflow."
    },
    {
        "title": "Using HTMX with Django",
        "author": "Admin",
        "description": "Get the reactivity of React without the complexity. Learn how to use HTMX to update page sections dynamically, handle form submissions via AJAX, and build a modern 'Single Page App' feel with pure HTML."
    },
    {
        "title": "Real-Time Apps with Channels",
        "author": "Admin",
        "description": "Go beyond standard HTTP requests. Learn how to use Django Channels to implement WebSockets, allowing for real-time features like chat rooms, live sports updates, or collaborative document editing."
    },
    {
        "title": "The Service Layer Pattern",
        "author": "Admin",
        "description": "Organize large projects by moving business logic out of views and models. Learn how 'Services' make your code easier to read, test, and maintain by centralizing complex operations in one place."
    },
    {
        "title": "Generating Dynamic PDF Reports",
        "author": "Admin",
        "description": "Learn how to transform your database data into professional PDF documents. We cover using libraries like ReportLab or WeasyPrint to generate invoices, certificates, and reports on the fly."
    },
    {
        "title": "Custom Django Admin Actions",
        "author": "Admin",
        "description": "Turn the Django Admin into a powerful tool for your staff. Learn how to add custom buttons that perform bulk operations, such as 'Export selected to CSV' or 'Send notification to selected users'."
    },
    {
        "title": "Optimizing Database Indexes",
        "author": "Admin",
        "description": "Learn how to use database indexes to speed up slow queries. This article explains how indexes work behind the scenes and which columns are the best candidates for indexing to improve application performance."
    },
    {
        "title": "Internationalization (i18n)",
        "author": "Admin",
        "description": "Prepare your app for a global audience. Learn how to mark strings for translation and set up language switching so your site can serve users in their native language based on their browser settings."
    }
    ]
    return render(request,"pages/articles.html",{"articles":articles})

def contact(request):
    return render(request,"pages/contact.html")

