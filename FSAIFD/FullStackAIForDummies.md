# Full Stack AI For Dummies
## Introduction
OK, so you decided to take the plunge. You see the ads popping up every week. “Full-stack developer wanted”. You do a bit of research. The median salary for someone who has been doing this for a long time can earn hundreds of thousands of dollars. Not bad. 

You may have worked in an IT office with Reggie, the resident full-stack developer in your office. While he sometimes seems he’s two seconds away from having another meeting, he seems like a nice enough guy. 

A fleeting thought is that if Reggie can do it, so can you. Just learn some basic skills. Take the time to learn what you need to learn. Make the commitment. It’s true that you haven’t kept your commitment to going to the gym every day, this is different. You don’t have to stretch your muscles and lift heavy weights over your shoulders. Just open your laptop, and get started, right?

Sort of.

Before we go any further, let’s get a couple of things straight. Reggie is always two seconds away from going to a meeting because he often is going to another meeting. He’s effectively the CEO of your company’s infrastructure. Reggie had not only spent a long time building up the skills he learned, he’s constantly learning new skills to stay alongside other developers who can either take over his job or make his job miserable. 

If Reggie is competent enough at his job, getting an urgent phone call at 2 in the morning is not an uncommon thing. He has to find a connection that is broken, figure out how to fix it, and get it done as soon as possible before other people are woken from their slumber to ask Reggie what’s going on. 

Reggie has to keep a tight leash on the people working directly with him. He’s not a bad manager, but he must ensure that everything is running smoothly so that he won’t be interrupted at 2 in the morning with an urgent phone call. Tough decisions have to be made, and Reggie, as captain of his ship, needs to make sure they are plotting the correct course forward. 

Let’s put Reggie aside for a few minutes. In a course such as this, where you are expected to learn as much as possible in about 12 weeks, it’s an extremely daunting task. You will be asked to learn multiple programming languages. You will be asked to understand how different parts of different languages and components fit together. And you will be expected in the end to have as much of this knowledge in your head, and not rely on AI for all your answers.

Rather than going into the various topics right here, let's just assume you are undaunted, and are willing to make the commitment to becoming a full-stack engineer. First of all, I wish you a lot of luck in your journey!

Secondly, let's clear up what you're getting yourself into:
### Front-end developer
This is the person who writes the code that the end-user sees. The end user can be anyone from your family to thousands of customers looking for a deal on clothing to a dating app. Although writing code for mobile devices does fall under the rubric of front-end developer, we will not be covering those specific subjects in this document. 

Front-end developers must be able to properly display each part of their web pages to their intended customers. Part of that will be using different sections to emphasize different parts of your page. 

You need to ensure you’re using the correct types of tags, which in turn must be associated with the right type of CSS settings. Fortunately, there are many videos on YouTube to allow you to get started writing basic web pages. Although learning CSS can be tricky, I would suggest using a CSS Framework. These are ‘libraries’ you can quickly add to your web pages. Look for frameworks such as:

- https://getbootstrap.com/
- https://tailwindcss.com/
- https://simplecss.org/
- https://bulma.io/

Don’t waste time trying to study them all. Check each one out for a minute or two, pick one and go with it. Only if your demands need it should you go to a different Framework.

### Back-end developer
Back-end developers are required to ensure that any data stored, access, manipulated and removed from a company’s servers are accessible only to those who should access them and make sure that the data being stored on the servers are accurate. Back-end developers must learn about CRUD regarding APIs:
- **Create**: Creating new data in a database.
- **Read**: Reading data from a database.
- **Update**: Updating data in a database.
- **Delete**: Deleting data in a database.

Back-end developers must be able to find their way around databases. There are two primary types of databases:
- **SQL**: Structured Query Language - A programming language used to store, retrieve, update, and manage data in relational databases. A simple example would be information a bank keeps. There are dozens of different information that must be kept and cross-referenced. 
- **NoSQL**: NoSQL databases are non-relational databases designed to store and query unstructured, semi-structured, or fast-changing data without rigid row-and-column tables. 

For the purpose of this document, we will focus on an SQL database.
### Final words and a little about me
You might be wondering about the person writing this. Is he some super-successful developer? How much does he know about all this?

I’m still working on the super-successful full-stack developer part. I spent more than 20 years as a QA Engineer, but my career began in 1996 in what we’d now call a bootcamp, learning COBOL during the [Y2K era](https://en.wikipedia.org/wiki/Year_2000_problem "Learn more about the Y2K bug"). I drifted into testing, found I enjoyed it, and eventually put my programming skills to work writing automated tests in Selenium WebDriver.

The Developers Institute full-stack bootcamp reignited my passion for programming. Even with the basics under my belt, I still struggled with the homework. I wanted to boil down what I was learning so that someone else, especially someone new to IT, might find a demanding course a little easier to get through.

At my last couple of jobs, I wrote docs so someone could walk in tomorrow morning and get up to speed in a day. Maybe I was a little too good at that. I hope these pages help you understand the concepts and change the code to make it your own. If they do, drop me a line. It would make my day.
## Setting your computer up
Because we will be going through many different topics and using many different tools, you should prepare yourself by setting up the following tools. We will discuss these tools in more detail as we go through them.
- **Python**: 					Python is a versatile and beginner-friendly programming language. It is used for everything from learning how to code to powering machine learning and AI applications.   
![Python](Python.jpg)  
Go to https://www.python.org. Click the Downloads tab and select the install manager for your operating system. As of this writing, the install manager is **Python 3.15.3**.  
For *Windows users*, be sure to check ***Add python to PATH*** when prompted on the installation. This ensures that Python will be available through your whole operating system.  
![Python Path](PythonPath.jpg)
- **IDE**: 						An IDE is short for **Integrated Development Environment.** It is software that bundles coding tools — like a code editor, compiler or interpreter, debugger, and build automation — into one unified interface so developers can write, test, and run code.  
A suggested IDE to use is Visual Studio Code. Go to https://code.visualstudio.com/download. Once you have it started, you can go to the Extensions section (View 🡪 Extensions), where you can find thousands of extensions built for Visual Studio Code. Search for Python and install it.  
![VS Code Extentions](VSCode.jpg)
- **Virtual Environment**: A virtual environment is an isolated workspace that allows you to manage dependencies and Python versions separately for different projects, preventing conflicts between them. This will be discussed more in **Advanced Python**.
- **Node.js**: Node.js brings JavaScript to the server-side, expanding its capabilities. It lets developers create servers, web apps, command line tools and scripts. https://nodejs.org/en  
![Node.js](NodeJS.jpg)
- **PostgreSQL**: PostgreSQL is a powerful, open-source relational database. This is what we will use when learning about databases. https://www.postgresql.org/  
![PostgreSQL](PostgreSQL.jpg)
- **Postman**: Postman is a powerful tool for testing and working with APIs.   
![Postman](Postman.jpg)
- **NPM**: NPM (*Node Package Manager*) is the package manager for Node.js packages/modules. This allows you to expand your projects to add extra packages without having to build extra code from scratch. https://docs.npmjs.com/getting-started
> When you are asked to install something on the command line, this is in reference to either the command console on Windows or the Terminal on Mac. Navigate to the folder you will be using and run `npm install -g npm` from there.

![NPM](NPM.jpg)
- **React**: React is a JavaScript library for building user interfaces. Although it is not part of the current course, it is still useful to know some basic information. https://react.dev/learn  
![React](React.jpg)
- **TypeScript**: TypeScript is JavaScript with a type system that helps you catch mistakes before you run your code, such as passing text to a function that expects a number. TypeScript code is converted to JavaScript so it can run in a browser or in Node.js.
https://www.typescriptlang.org/  
![TypeScript](TypeScript.jpg)
- **GitHub**: GitHub is an online platform where you can store and share projects tracked with Git. It helps people collaborate by letting them report issues, propose changes through pull requests, and review code before merging it. Git itself is a version control tool that tracks changes to your files so you can see what changed and restore earlier versions. It also lets you use branches to work on different changes in parallel and merge them when they’re ready. https://github.com/  
![GitHub](GitHub.jpg)  
To use GitHub, you must make a new account. You can then create a repository to save your files.  
- **Colab**: Google Colab runs code on a hosted runtime. That runtime has its own files, memory and installed packages. Create an account with your Google account to get started. https://colab.research.google.com/  
![Colab](Colab.jpg) 

- **Terminal or Command Prompt?**: Each machine has a built-in text-based command-line shell that lets you run commands, manage files, troubleshoot issues, and automate tasks with `batch` (.bat) scripts. What you have depends on your machine. Windows users can open a Command Prompt with *Window+cmd*. Mac users can open Terminal on their machines. For the purposes of this document, the term **Terminal** will be used for both.  

## A high-level description of how everything works together
We will be discussing many different topics over the coming weeks, including topics that will seem strange when you first use them. The following text is given here to give you an idea how everything works together, and where the end-goal will be.
### Programming basics
**Basic Python**. Python is a programming language you can use to automate tasks, process data, and build applications. You start with variables, strings, lists, dictionaries, conditions, loops, and functions. In the study assistant, a first Python script could go through a list of notes and print the ones that contain a keyword. That exercise teaches a pattern you’ll reuse throughout the course: take some input, apply a rule, and return a result.

**Basic JavaScript**. JavaScript is the language you use to make a web page respond to the user. Many ideas carry over from Python, including conditions, loops, and functions. In the browser, JavaScript can also interact with the DOM, the browser’s representation of the HTML page. The study assistant could listen for a form submission, read the question from an input field, and display the answer on the page.
### Building a full-stack application
**Advanced Python**. As a Python program grows, you learn to split it into modules, handle errors, work with files and external packages, and isolate dependencies in a virtual environment. You’ll also encounter tools such as classes for grouping related data and behavior, and decorators for wrapping functions with reusable behavior. For the study assistant, you could separate reading notes, preparing them for search, and answering questions into modules you can test independently.

**Advanced JavaScript**. Array methods such as map, filter, and reduce help you transform and summarize data. Promises and `async`/`await` help you work with operations that take time, such as a network request. In the study assistant, JavaScript can show a loading message while it waits for an answer, display the answer and its sources when they arrive, and show an error if the request fails.

*Node.js*. Node.js lets you run JavaScript outside the browser, including on a server. In the study assistant, a Node.js server could receive the browser’s question, contact the database or a Python service, and send an answer back. If you use both languages, Node.js runs the server-side JavaScript and Python runs in its own process or service. They can communicate through an API.

*SQL databases*. A relational database such as PostgreSQL stores structured information in tables. Each row in a notes table might hold a note’s ID, title, and text, while a separate table records the questions students asked. SQL is the language you use to insert, retrieve, update, and delete records. You could use it to retrieve all notes for one topic or link a saved question to the student who asked it.

*JSON*. JSON is a text format for exchanging structured data. It represents values such as strings, numbers, booleans, arrays, and objects. The browser could send a question as {"question": "What is tokenization?"}, then receive an answer and a list of sources in JSON. Both Python and JavaScript can convert between JSON text and their own data structures.

**APIs**. An API defines how one piece of software can request something from another. In a web API, an endpoint is a URL and HTTP method you use for a particular operation. For example, the study assistant might use GET /api/notes to read notes and POST /api/questions to submit a question. The browser uses fetch() to make the request, and the server sends back an HTTP status code and, often, a JSON response.

### Adding language and AI features
**Natural Language Processing (NLP)**. NLP is the field concerned with how computers analyze and work with human language. It includes tasks such as splitting text into tokens, detecting sentiment, and finding documents that are relevant to a question. In the study assistant, NLP techniques can help find notes about “splitting text into tokens” when a student searches for “tokenization.”

**Large Language Models (LLMs)**. An LLM is a model trained on large amounts of text to learn patterns in language. A text-generating LLM produces a response by repeatedly predicting the next token, which can be a word, part of a word, or punctuation. An LLM can use a question and accompanying notes to produce a plain-English explanation. It can also produce a fluent explanation with factual errors, so your application needs a way to check its answers.

**Generative AI (GenAI)**. Generative AI is the broader category of AI systems that produce content such as text, code, images, or audio. A text-generating LLM is one type of generative AI. When the study assistant finds relevant notes, it is doing retrieval. When it writes a new explanation based on those notes, it is using GenAI.

**Prompt engineering**. Prompt engineering means designing and testing the instructions, context, and examples you give a model. A study assistant prompt could say, “Explain the answer to a beginner in three sentences. Use the supplied notes, cite the note title, and say when the notes don’t contain enough information.” You can run that prompt against several questions and revise it when the answers miss your requirements.

**Retrieval-Augmented Generation (RAG)**. RAG gives an LLM relevant material at the time it answers. The study assistant can split notes into passages, search for passages related to a question, and include the best matches in the model’s prompt. One common search method uses embeddings, numerical representations that help compare the meaning of a question and a passage. The model can then answer using your course notes without you having to retrain it whenever those notes change.

**LLM evaluation**. Evaluation is how you check whether an AI feature works across a set of examples. For the study assistant, prepare questions with expected answers and source notes, plus some questions the notes can’t answer. Check whether the search found the right passage, whether each factual claim is supported by that passage, and whether the assistant handled missing information appropriately. A metric such as BLEU measures wording overlap with a reference, which can be useful for some tasks, while a factual or source check tells you whether the answer is supported.

**Open-source and open-weight LLMs**. Some models can be downloaded and run on your own machine, for example with Ollama. Open-weight means the trained model weights are available. A model’s license and the availability of other development materials determine what you can inspect, modify, or redistribute and whether it qualifies as open source. For the study assistant, you could try a local model and a hosted model on the same questions to compare answer quality, response time, and hardware needs.
### Connecting AI to tools
**Model Context Protocol (MCP)**. MCP is a standard that lets an AI application discover and access tools and data exposed by an MCP server. For example, the study assistant might connect to a server that offers a search_notes tool. The AI application can discover how to call that tool and make it available to the model. The tool itself could use a database query or an API behind the scenes.

**Agentic AI**. An agentic application gives a model some control over which steps to take to reach a goal. A fixed RAG workflow can search once and then generate an answer. An agentic study assistant could search for a term, inspect what came back, revise its search, and decide whether it has enough information to answer. The application still defines the available tools, which actions require approval, and when the workflow must stop.
### Recognizing the libraries and using AI to learn
**Common libraries and modules**. Think of these by the job they do. In Python, json reads and writes JSON, pathlib works with file paths, NumPy handles numerical arrays, pandas works with tables, and scikit-learn provides traditional machine-learning tools and metrics. For language-model work, PyTorch handles tensors and model training, Hugging Face Transformers loads models and tokenizers, Datasets loads and processes datasets, Accelerate helps run PyTorch code across devices, and Evaluate helps compute metrics. In the browser, the DOM and fetch() are built-in APIs. React helps build interfaces, Express helps define Node.js server routes, and pg connects Node.js to PostgreSQL. For AI workflows, LlamaIndex can help connect documents to retrieval, and LangGraph can help define multi-step workflows that keep track of their state.

**Using Claude or ChatGPT effectively**Update. Use AI as a tutor, debugging partner, and code reviewer. Start by stating the goal, what you tried, and what you expected to happen. Paste the smallest relevant code sample and the exact error, with credentials and personal data removed. Ask for one hint at a time when you’re learning, or for the smallest proposed fix and a test case when you’re debugging. Before keeping generated code, run it, test a normal input and an edge case, and explain in your own words why it works. A useful prompt is “Help me debug this one step at a time. Give me one thing to inspect first, wait for my result, and show the full fix only if I ask.”

## The basics of web pages - HTML, CSS and JavaScript 
Websites come in thousands of varieties, with an almost endless range of colors and styles. HTML (Hypertext Markup Language) defines the structure of a web page, CSS (Cascading Style Sheets) determines how it looks, and JavaScript makes it interactive. In case you were wondering, JavaScript borrowed its name from Java, though the two are very different languages.

To see how they work together, imagine it’s the year 2100 and we can 3D-print a human from scratch. First, we’d need to define the body: a head connected by a neck, two arms with elbows and wrists, hands with five fingers each, and two legs with knees, ankles, and feet. Think of that structure as HTML. CSS would determine things like hair color and the size and shape of each feature. JavaScript would let our human bend a knee, turn their head, or grasp an object.

That’s a LOT to think about, and we’ve only covered the outside! Does our human have eyelashes? How far can they twist their waist or bend their wrist? If we had to write code for a human body, even the basics could take thousands of lines.

### HTML

Thankfully, writing a basic web page is a lot less time consuming. If you want to have a little fun, you can try the [Programiz HTML online compiler](https://www.programiz.com/html/online-compiler).

An HTML comment opens with `<!--` and closes with `-->`.

**For right now, you can ignore the top part of an HTML page:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="stylesheet" href="style.css" />
  <title>Browser</title>
</head>
```
If HTML defines the ‘body’ of our human (after all, the main tag in HTML after `\<head\>` is `\<body\>`), the next part is the CSS.

### CSS 
Once we’ve built our human’s body, we still have plenty of decisions to make. What color are their eyes and hair? Do they have freckles? Does the hair on their arms have a different shade?

CSS (Cascading Style Sheets) lets us make similar choices for a web page. In the example below, CSS changes the date and time to Arial, gives the page pale yellow text on a dark background, and makes the list hot pink.
CSS can express colors in hexadecimal, which uses 16 symbols: 0–9 and A–F. In a six-digit color like #FE019A, each pair gives the amount of red, green, or blue on a scale from 0 to 255. FE is 254, 01 is 1, and 9A is 154, so #FE019A is the same as rgb(254, 1, 154).

#### Code example
Save your CSS in a separate `styles.css` file and link it from the HTML <head>. The href tells the browser where to find the stylesheet relative to the HTML file.

Save both files in the same folder and open the HTML file in your browser.  
`index.html`
```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Café specials</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <h1>Café specials</h1>
  <p class="date">Thursday, 10 December · 10:30 a.m.</p>
  <ul class="specials">
    <li>Vanilla latte</li>
    <li>Blueberry muffin</li>
    <li>Hot chocolate</li>
  </ul>
</body>
</html>
```

`styles.css`
```css
body {
  background-color: #1C1724;
  color: #FFE28A;
}

.date {
  font-family: Arial, sans-serif;
}

.specials {
  color: #FE019A;
}
```

**Before and After**:  
![Before CSS](BeforeCSS.jpg)  
![After CSS](AfterCSS.jpg) 

### JavaScript (basic notes)
Now that our human looks the way we want, let’s give it something to do. A body that just sits in a chair won’t get very far. On a web page, JavaScript lets us decide what happens when someone clicks a button. We’re still working on the space portal.

Think of a button as a fingertip. The HTML gives us something to press, and JavaScript acts like a nerve that carries the signal. First, we give the button an ID so JavaScript can find it.

`index.html`
```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My first JavaScript button</title>
  <script src="script.js" defer></script>
</head>
<body>
  <button type="button" id="myButton">Click me!</button>
</body>
</html>
```

In `script.js`, **getElementById** finds the button and addEventListener tells it what to do when it’s clicked. The `defer` attribute lets the browser read the HTML before running the script, so the button is already there.

```js
const button = document.getElementById('myButton');

button.addEventListener('click', () => {
  alert('Button was clicked!');
});
```

Save both files in the same folder, open `index.html` in a browser, and click **Click me!**. The browser displays a pop-up that says **Button was clicked!**

![JS Button Alert](ClickMe.jpg) 

## Python Basics
Python is often a first programming language because its syntax is easy to read and you can write useful programs with just a few lines. 

One thing you’ll notice right away is that Python uses **indentation** to show which lines belong together. In the example below, the indented `print()` runs only if the test result is "failed".
```python
test_result = "failed"

if test_result == "failed":
    print("Check the test logs.")
```

Python also has a large collection of libraries, which are reusable pieces of code. Its standard library comes with tools for tasks like reading files and working with dates. You can install additional packages with `pip`, such as **pytest** for automated tests, **pandas** for analyzing data, or **FastAPI** for building web APIs. Some of these libraries will be discussed in Advanced Python.

> The name 'Python' was given by its creator, Guido van Rossum, in honor of the British comedy show *Monty Python's Flying Circus*. 

### pip
`pip` is Python’s package installer. To install it on your machine, open your Terminal and run the appropriate command:
* **Windows**: `py -m ensurepip --upgrade`
* **MacOS**: `python -m ensurepip --upgrade`
* **Linux**: `python -m ensurepip –upgrade`

If your code needs a package you haven’t installed yet, run `pip install <package>`.

For example, when you start learning machine learning, you will have to install a package called `nltk`, the **Natural Language Toolkit (NLTK)**, a free, open-source Python library for working with human language data and building **natural language processing (NLP)** programs. 

To install `nltk` on your machine, run the command `pip install nltk` on your command line.

### Getting Started
Create a file with the extension .py (for example `testing.py`). Inside this file, you can start writing Python code. 

A couple of things to mention first:
- Python uses spaces to differentiate between the header of a block of code and the code being used inside that header. 
- Comments can be written using a Hashtag. Multi-line comments can be used with three quotation marks at the beginning and end of the comment. 
For example:  
`print(“This is code”) # This is a comment.`  
`“””`  
`This is an example of multi-line comments.`  
`Nothing in this block will be used as code.`  
`“””`

Python is **case sensitive**. Most names in Python are in *lowercase*, with multiple words separated by an undercase. For example:
- `user_age`
- `get_data()`

Exceptions to this rule will be shown when appropriate.
### Basic commands
* `print`: `print(“Hello world”)` – Prints the data in the quotes on the terminal.
* Use a newline command `\n` to print data to multiple lines.
`print(“Hi there! \nThis text will be on a second line.”`
* `type`: `type(10)` – Displays the type of the object. 
* `input`: `input(“Please enter your age: “)` – Allows user to input a value. 
> Nothing will happen here after the user enters something, since there is nothing to save the value you enter.
* `len`: `len(“This is my birthday”)` – Displays the length of the object. Here, len = 19.

### Variables
Variables are symbolic names that point to data values stored in memory. For example:  
`name = "Alice" # String (text)`   
`age = 30 # Integer (whole number)`   
`height = 5.7 # Float (decimal number)`  
`is_active = True # Boolean (True or False)`  
A **string** is a sequence of characters used to represent text. Strings are represented with single quotes (') or double quotes ("). A string can be a mixture of letters, numbers or symbols. `“Hello world”` and `“123456”` are both strings as long as they have quotes surrounding them.  
An **integer** is a whole number.  
A **float** is a number with a decimal place. A number like 4.0 is still a float because of the decimal.  
A **boolean** is a true or false flag.  

Variables can have the type of the value changed. For example:  
`x = 10 # Variable x has type` **Integer**  
`x = 'a' # Variable x now has type` **String**

Variables of different types cannot be added together.  
```
firstname = “Barry”  
lastname = “Hammer”  
fullname = firstname + lastname # Displays as BarryHammer```

age = 50
newtext = firstname + age # Returns an error.
```

### Basic Math
* *Addition*: 10+ 5 → **15**
* *Subtraction*: 10 – 5 → **5**
* *Multiplication*: 4 * 2 → **8**
* *Division*: 5 / 2 → **2.5**
* *Modulo*: 7 % 2 → **1**  
  * Modulo delivers the remainder value after division. So 7/2 = 3 remainder 1.
* *Exponent*: 2 ** 3 → 8
* *Absolute value*: abs(-4) → 4 
* *Rounding*: round(3.1415, 2) → 3.14
  * Rounding will round a number to the specified amount of digits. So `round(3.141526, 2)` will round to 3.14 with 2 decimal places.
* *Min*: `print(min(8, 3, 12))` → 3
* *Max*: `print(max(8, 3, 12))` → 12 
* *Sum*: `print(sum((8, 3, 12)))` → 23

> Use an single equal sign (`=`) to assign a value to a variable. Use a double equal sign (`==`) to compare two values.  
`x = 10`  
`x == 5+5`

### User Input
For basic Python, user input comes in the terminal. User input is used for a variable.

* **String**: `firstname = input(“Please enter your first name: “)`  
`print(firstname)`
* **Integer**: `age = int(input(“Please enter your age: “)`  
`print(age)`
* **Float**: `price = float(input(“Please enter the price of your groceries: “)`  
`print(price)`

> `input` by default returns a string value. To get an integer or a float, wrap the input accordingly.

### Formatting Strings
It is possible to enter variables as part of strings. A cumbersome way of doing so would be to ‘add’ each variable to the string:

```
firstname = "Greg"  
lastname = "Baily"  
movie = "The Shining"  

print("My friend " + firstname + " " + lastname + " loves the movie " + movie + ".")
``` 
```
My friend Greg Baily loves the movie The Shining.
```

The problem with this concatenation is that you can only add strings to each other.

```
firstname = "Greg"  
lastname = "Baily"  
movie = "The Shining"  
age = 50  
print("My friend " + firstname + " " + lastname + " is " + age + ".")
```  
<pre><code><span style="color: red;">TypeError: can only concatenate str (not "int") to str</span></code></pre>

You could get around this by changing the integer to a string:
```
firstname = "Greg"
lastname = "Baily"
age = 50

print("My friend " + firstname + " " + lastname + " is " + str(age) + ".") # Emphasis added
```
```
My friend Greg Baily is 50.
```

But a much better way to get around this would be to add the variables directly to the string.

Use the letter f (for *format*) at the beginning of the output string, then add variables in {curly brackets}. The variables will then be directly inputted into the string.
```
firstname = "Greg"
lastname = "Baily"
age = 50

print(f"My friend {firstname} {lastname} is {age}.")
```
```
My friend Greg Baily is 50.
```
### Conditions – if, else, elif, ternary operator

In Python, you can check to see if a value is true or false and perform appropriate actions depending on the result.
```
age = 16
if age >= 18:
    print("You can vote.")
else:
    print("You cannot vote yet.")
```
>  In Python, you **must** indent a line following a colon `:`. Failure to do so will result in an error.

You can shorten a single if/else test by using a **ternary operator**. The ternary operator uses an **if** in the statement to determine if a condition will happen or another condition will happen.

For our example above, it can be rewritten as follows:
```
age = 16
voter = "You can vote" if age >= 18 else "You cannot vote yet."
print(voter)
```
When you need to string multiple if statements together, use elif – else if. 
```
score = 82 
if score >= 90: 
    print("Grade: A") 
elif score >= 80: 
    print("Grade: B") 
elif score >= 70: 
    print("Grade: C") 
else: 
    print("Grade: F")
```
### Collections of items
In Python, there are multiple ways to collect data together. 

* **List**: An ordered, mutable collection of elements. Items in a list can be changed. Items are found by their index, a number starting from 0 and increasing by 1 with each new item.
```
a = ["apple", 42, 3.14, True]
# Accessing element from index 0
print(a[0])  # apple
# Modifying an element at index 1
a[1] = 100
print(a) # ['apple', 100, 3.14, True]
```
* **append(x)**: Adds a single item x to the end.
```
fruits = ['apple', 'banana'] 
fruits.append('cherry') 
print(fruits) # ['apple', 'banana', 'cherry']
```
* **extend(iterable)**: Adds all items from an iterable to the end.
```
nums = [1, 2] 
nums.extend([3, 4]) 
print(nums) # [1, 2, 3, 4]
```
* **insert(i, x)**: Inserts item x at index i.
```
letters = ['a', 'c'] 
letters.insert(1, 'b') 
print(letters) # ['a', 'b', 'c']
```
* **remove(x)**: Removes the first item equal to x.
```
colors = ['red', 'blue', 'red'] 
colors.remove('red') 
print(colors) # ['blue', 'red']
```
* **pop([i])**: Removes and returns item at index i (defaults to last).
```
items = [10, 20, 30] 
last = items.pop() # Returns 30; items is now [10, 20] 
first = items.pop(0) # Returns 10; items is now [20]
```
* **clear()**: Removes all items from the list.
```
data = [1, 2, 3] 
data.clear() 
print(data) # []
```
* **index(x)**: Returns the index of the first occurrence of x.
```
animals = ['cat', 'dog', 'bird', 'dog'] 
print(animals.index('dog')) # 1 
print(animals.index('dog', 2)) # 3 (searches starting from index 2)
```
* **count(x)**: Returns the number of times x appears.
```
scores = [100, 90, 100, 85] 
print(scores.count(100)) # 2
```
* **sort()**: Sorts a list in ascending order.
```
words = ['banana', 'pie', 'apple'] 
words.sort() 
print(words) # ['apple', 'banana', 'pie'] 
words.sort(key=len, reverse=True) # Sorts by length of word, going from largest to smallest
print(words) # ['banana', 'apple', 'pie']
```
* **reverse()**:Reverses the order of the list.
```
seq = [1, 3, 2] 
seq.reverse() 
print(seq) # [2, 3, 1]
```
* **copy()**: Returns a shallow copy of the list.
  * A shallow copy creates a new list that holds references to the same elements. Any nested mutable objects are shared between the original and the copy.

```python
original = [1, 2, 3]
clone = original.copy()
clone.append(4)
print(original)  # [1, 2, 3]
print(clone)     # [1, 2, 3, 4]
```
### Array
An array stores elements of a single specified type. A Python list can store elements of different types. Items in arrays can also be changed. To use an array, the `module` array must be imported.

<pre><code>
import array as arr

# Creating an integer array
a = arr.array('i', [1, 2, 3, 4]) # i tells Python to store the values as signed integers.

# Accessing elements by index 0
print(a[0]) # 1

# Modifying an element
a[1] = 10

print(a)  # array('i', [1, 10, 3, 4])
arr = array.array('i', [1, 2])
arr.fromlist([3, 4])  # Appends items from a list (raises a <span style="color: red;">TypeError</span> if types mismatch)
</code></pre>

### Tuple
A tuple is an ordered and immutable collection of elements. It is often used when we want to ensure that a sequence of values remains constant throughout the program. Elements can’t be modified once the tuple is created, but they can be removed and new data added.
```
tup = ("apple", 42, 3.14)

# Accessing elements
print(tup[1]) # 42

# Print Tuple
print(tup) # ('apple', 42, 3.14)

numbers = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5) 

# Count how many times 7 appears 
x = numbers.count(7) 
print(x) # Output: 2 

# Count an item that doesn't exist 
y = numbers.count(99) print(y) # Output: 0

fruits = ('apple', 'banana', 'cherry', 'banana') 
# Find the index of the first 'banana' 
x = fruits.index('banana') 
print(x) # Output: 1 

# Search for 'banana' starting from index 2 
y = fruits.index('banana', 2) 
print(y) # Output: 3
```

* **Tuple packing**: When you assign multiple comma-separated values to one variable, Python automatically bundles them into a tuple—even if you don't use parentheses.
```
# Packing values into a tuple (parentheses are optional) 

user_info = "Alex", 28, "Developer" 
print(user_info) # Output: ('Alex', 28, 'Developer') 

print(type(user_info)) # Output: <class 'tuple'>
```
* **Tuple unpacking**: You can extract the items from a tuple into separate variables. The number of variables on the left must match the number of items in the tuple, or Python will raise a **ValueError**.
```
user_info = ("Alex", 28, "Developer") 

# Unpacking into individual variables 
name, age, role = user_info 

print(name) # Output: Alex 
print(age) # Output: 28 
print(role) # Output: Developer
```
* **Extended unpacking**: If you don't know how many items are in a tuple—or only care about a few—use the asterisk (*) operator to catch the remaining items into a list
```
scores = (98, 92, 85, 79, 74) 

# Grab the highest, lowest, and group the rest together 

highest, *middle, lowest = scores 
print(highest) # Output: 98 
print(middle) # Output: [92, 85, 79] (Note: this is a list) 

print(lowest) # Output: 74
```
* **Unpacking from a function**: 
```
def get_dimensions(): 
    return 1920, 1080 # Automatically packs into a tuple 
width, height = get_dimensions() # Unpacks immediately
```
* **Ignoring unwanted values**:
```
person = ("Sam", 34, "London") 
name, _, city = person # Ignores the age
```
> The `_` is used here as an unwanted variable.
### Set
A set is a built-in, ***unordered*** collection of unique, hashable elements. It is optimized for fast membership testing, removing duplicates, and performing mathematical set operations.
```
# Using curly braces 
fruits = {"apple", "banana", "cherry", "apple"} print(fruits) # Output: {'banana', 'cherry', 'apple'} 

# Converting a list to remove duplicates 
numbers = set([1, 2, 2, 3, 4]) 
```
* **add()**: Adds an element to the set.
```
s = {1, 2, 3}
s.add(4)
print(s) # {1, 2, 3, 4}
```
* **clear()**: Removes all elements from the set.
```
s = {1, 2, 3}
s.clear()
print(s) # set()
```
* **copy()**: Returns a shallow copy of the set.
```
s = {1, 2, 3}
c = s.copy()
print(c) # {1, 2, 3}
```
* **difference()**: Returns a set containing elements present in the first set but not in the second set.
```
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a.difference(b)) # {1, 2}
```
* **difference_update()**: Removes common elements from the original set.
```
a = {1, 2, 3, 4}
b = {3, 4, 5}
a.difference_update(b)
print(a) # {1, 2}
```
* **discard()**: Removes an element from the set if it exists.
``
s = {1, 2, 3}
s.discard(2)
print(s) # {1, 3}
```
* **frozenset()**: Creates an immutable set. Elements cannot be changed or added to the set.
```s = frozenset([1, 2, 3])
print(s) # frozenset({1, 2, 3})
```
* **intersection()**: Returns common elements from two or more sets.
```
a = {1, 2, 3}
b = {2, 3, 4}
print(a.intersection(b)) # {2, 3}
```
* **intersection_update()**: Updates the set with only the elements that are common to both sets.
```
a = {1, 2, 3}
b = {2, 3, 4}
a.intersection_update(b)
print(a) # {2, 3}
```
* **isdisjoint()**: Returns **True** if two sets have no common elements.
```
a = {1, 2}
b = {3, 4}
print(a.isdisjoint(b)) # True
```
* **issubset()**: Returns **True** if all elements of one set are present in another set.
```
a = {1, 2}
b = {1, 2, 3, 4}
print(a.issubset(b)) # True
```
* **issuperset()**: Returns **True** if a set contains all elements of another set.
```
a = {1, 2, 3, 4}
b = {1, 2}
print(a.issuperset(b)) # True
```
* **pop()**: Removes and returns an element from the set to be used by a variable.
```
s = {1, 2, 3}
print(s.pop()) # 1
print(s) # {2, 3}
```
* **remove()**: Removes the specified element from the set.
```
s = {1, 2, 3}
s.remove(2)
print(s) # {1, 3}
```
* **symmetric_difference()**: Returns elements that are present in either set but not in both.
```
a = {1, 2, 3}
b = {3, 4, 5}
print(a.symmetric_difference(b)) # {1, 2, 4, 5}
```
* **symmetric_difference_update()**: Updates the set with the symmetric difference of two sets.
```
a = {1, 2, 3}
b = {3, 4, 5}
a.symmetric_difference_update(b)
print(a) # {1, 2, 4, 5}
```
* **union()**: Returns a new set containing all unique elements from the sets.
```
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b)) # {1, 2, 3, 4, 5}
```
* **update()**: Adds all elements from another iterable to the set.
```
a = {1, 2}
b = {3, 4}
a.update(b)
print(a) # {1, 2, 3, 4}
```
### Dictionary
In Python, a dictionary is a built-in data structure that stores data in ***key-value*** pairs. This means that each value in a dictionary is associated with a unique key.
* **Ordered**: Items keep the exact order in which they were.
* **Mutable**: You can add, change, or remove items after creating the dictionary.
* **Unique, immutable keys**: Keys ***cannot*** be duplicated and must be immutable types like strings, numbers, or tuples (lists cannot be keys).
* **Flexible values**: Values can be any data type, including lists, other dictionaries, or duplicates

1. Create a dictionary
```
user = {
    "name": "Alex",
    "age": 28,
    "is_active": True
}
In the dictiponary `user`, key `name` is associated with value `Alex`, and so on.
```
2. Access values
```
print(user["name"])           # Output: Alex
print(user.get("email"))      # Output: None (avoids KeyError if missing)
```
3. Add or update items
```
user["email"] = "test@test.com"  # Adds a new key-value pair
user["age"] = 29             # Updates an existing value
```
4. Remove items
```
del user["is_active"]        # Deletes the key-value pair
age = user.pop("age")        # Removes the key and returns its value
```
5. Loop through a dictionary
```
for key, value in user.items():
    print(f"{key}: {value}")
```
* **get(key, default=None)**: Retrieves the value for a key. If the key is missing, it returns None (or your specified default) instead of crashing with a KeyError
```
user = {"name": "Alice", "role": "Admin"} 
print(user.get("name")) # Output: Alice 
print(user.get("age", "Unknown")) # Output: Unknown
```
* **keys(), values(), and items()**: Return dynamic view objects of the dictionary's contents. If the dictionary updates later, these view objects update automatically
```
user = {"name": "Alice", "role": "Admin"} 
print(list(user.keys())) # Output: ['name', 'role'] 
print(list(user.values())) # Output: ['Alice', 'Admin'] 
print(list(user.items())) # Output: [('name', 'Alice'), ('role', 'Admin')]
```
* **update(other)**: Adds new key-value pairs from another dictionary (or an iterable of tuples). Existing keys are overwritten.
```
user = {"name": "Alice", "role": "User"} 
user.update({"role": "Admin", "active": True}) 
print(user) # Output: {'name': 'Alice', 'role': 'Admin', 'active': True}
```
* **setdefault(key, default=None)**: Returns the value if the key exists. If it does not exist, it inserts the key with the default value and returns that new value.
```
user = {"name": "Alice"} 
user.setdefault("role", "Guest") # Inserts 'role': 'Guest' 
user.setdefault("name", "Bob") # Does nothing because 'name' exists 
print(user) # Output: {'name': 'Alice', 'role': 'Guest'}
```
* **pop(key, default)**: Removes the specified key and returns its value. Providing a default prevents a KeyError if the key is absent.
```
user = {"name": "Alice", "role": "Admin"} 
removed_role = user.pop("role") 
print(removed_role) # Output: Admin 
print(user) # Output: {'name': 'Alice'}
```
* **popitem()**: Removes and returns the last inserted key-value pair as a tuple.
```
user = {"name": "Alice", "role": "Admin"} 
last_item = user.popitem() 
print(last_item) # Output: ('role', 'Admin') 
print(user) # Output: {'name': 'Alice'}
```
* **clear()**: Removes all items, leaving an empty dictionary.
```
user = {"name": "Alice", "role": "Admin"} 
user.clear() 
print(user) # Output: {}
```
* **copy()**: Returns a shallow copy. Top-level changes to the copy won't affect the original, though nested mutable objects (like lists inside the dictionary) are still shared.
```
original = {"name": "Alice"} 
clone = original.copy() 
clone["name"] = "Bob" 
print(original) # Output: {'name': 'Alice'}
```
> In the above example, `clone` had the key-value of "name": "Alice". It was then changed to "name": "Bob". The original dictionary was not affected
* **dict.fromkeys(iterable, value=None)**: A class method that builds a brand-new dictionary using elements from an iterable as keys, all assigned to the same starting value.
```
fields = ["name", "email", "phone"] 
empty_form = dict.fromkeys(fields, "N/A") 
print(empty_form) # Output: {'name': 'N/A', 'email': 'N/A', 'phone': 'N/A'}
```
### Loops
Loops allow you to reuse code multiple times until a condition is met.

A **for** loop iterates over a sequence (like a list, string, dictionary, or tuple) or a fixed range of numbers. Use it when you know how many times you want the code to run.
```
# Iterating over a list 
fruits = ["apple", "banana", "cherry"] 
for fruit in fruits: 
    print(fruit) 
# Output:
apple
banana
cherry
```
```
# Repeating a fixed number of times using range().
# Range format: (start, stop, step). Step defines how much of a jump to the next value. 
# If range(0, 10, 2), every second (even) number up until 10 is used.

for i in range(3): 
    print(i)
# Output:
0
1
2
```

A **while** loop repeats a block of code as long as a specific condition remains True. Use it when you don't know ahead of time how many iterations you will need.
```
count = 0 
while count < 3: 
    print(count) 
    count += 1
```
#### break/continue/pass
To prematurely break out of a loop, use either a break, continue or pass. 
* **break**: Terminates the loop immediately. Stops a search once a target item is found.
```
for num in range(1, 6): # (start = 1, stop = 6, step is not defined here) 
    if num == 3: 
        break # Stops the loop completely when num is 3.
    print(num)
```
* **continue**: Jumps straight to the next iteration.
```
for num in range(1, 6): 
    if num == 3: 
        continue # Skips printing 3, but keeps going 
    print(num)
```
* **pass**: Does nothing (null operation). Acts as a placeholder for unimplemented code.
```
for i in range(5):
    if i == 3:
        pass  # Placeholder for future code
    print(i)
```
### enumerate
This lets you loop over a sequence and get both the index and the item at the same time.
```
fruits = ["apple", "banana", "cherry"] 
for count, fruit in enumerate(fruits, start=1): 
    print(f"{count}. {fruit}")
# Output:
1. apple 
2. banana 
3. cherry
```
### zip 
Pairs elements from multiple lists (or other iterables) so you can loop through them simultaneously. 
```
names = ["Alice", "Bob", "Charlie"] 
scores = [85, 92, 78] 
for name, score in zip(names, scores): 
    print(f"{name} scored {score}")
# Output:
Alice scored 85 
Bob scored 92 
Charlie scored 78
```
```
items = ["Apples", "Bananas"] 
prices = [1.50, 0.75] 
quantities = [3, 5] 
for item, price, qty in zip(items, prices, quantities): 
    print(f"{qty} {item}: ${price * qty:.2f}")
# Output:
3 Apples: $4.50
5 Bananas: $4.25
```
### Functions
A Python function is a reusable, named block of code that performs a specific task and only runs when called. Functions organize programs into modular pieces and prevent code repetition.

Define a function using the `def` keyword, a function name, parentheses (), and a colon :.
```
# Define the function 
def greet(name): 
    return f"Hello, {name}!" 

# Call the function 
message = greet("Alice") 
print(message) # Output: Hello, Alice!
```

### *args, **kwargs

`*args` collects an unknown number of positional arguments into a tuple, while `**kwargs` collects an unknown number of keyword arguments into a dictionary.

In the example below, we are making a simple `order_pizza` definition, where the size will always be only one option. The amount of toppings, however, can be *none, one or multiple options*. Similarly, the delivery details are unknown until defined when calling the function.
```
def order_pizza(size, *toppings, **details): 
    print(f"Size: {size}") 
    print(f"Toppings: {toppings}")  
    print(f"Details: {details}") 

order_pizza("Large", "mushrooms", "olives", delivery=True, tip=5)
Output:
Size: Large
Toppings: mushrooms, olives
Details: {delivery: True, tip: 5}
```
### Lambda Functions
Lambda functions are small, anonymous one-line functions created with the `lambda` keyword (e.g., `square = lambda x: x * x`). This is often used for short operations inside functions like `map()` or `filter()`.
```
# Regular function 
def add(x, y): 
    return x + y 

# Equivalent lambda function 
add_lambda = lambda x, y: x + y 

print(add_lambda(5, 3)) # Output: 8
```
```
numbers = [1, 2, 3, 4] 

squared = list(map(lambda x: x ** 2, numbers)) 
print(squared) # Output: [1, 4, 9, 16]
```
### map()
The `map()` function in Python applies a given function to every item in one or more iterables (like lists or tuples) and returns a lazy iterator (a map object) with the results. 
```
def square(n): 
    return n * n 

numbers = [1, 2, 3, 4] 
squared = map(square, numbers) 
print(list(squared)) # Output: [1, 4, 9, 16]
```
```
list_a = [1, 2, 3] 
list_b = [4, 5, 6] 
sums = list(map(lambda x, y: x + y, list_a, list_b)) 
print(sums) # Output: [5, 7, 9], adds iterable of first list with iterable of second list.
```
### filter()
The `filter()` function in Python extracts elements from an iterable (like a list, tuple, or set) that satisfy a specified condition. It takes a testing function and an iterable, returning a filter object (an iterator) containing only the items for which the function returns True.
```
words = ["apple", "banana", "avocado", "cherry", "apricot"] 

# Keep only words starting with 'a' 
a_words = list(filter(lambda word: word.startswith("a"), words)) 
print(a_words) # Output: ['apple', 'avocado', 'apricot']
```
### functools.reduce()
`functools.reduce()` applies a two-argument function cumulatively to the items of an iterable from left to right, reducing the sequence to a single value.
```
from functools import reduce 

numbers = [1, 2, 3, 4] 
product = reduce(lambda x, y: x * y, numbers) 
print(product) 
# Output: 24
# Takes the first two items (1 and 2) and computes 1 * 2 = 2. 
# Takes that result (2) and the next item (3) to compute 2 * 3 = 6. 
# Takes that result (6) and the final item (4) to compute 6 * 4 = 24. 
```
```
from functools import reduce 

sets = [{1, 2, 3}, {2, 3, 4}, {2, 3, 5}] 
common = reduce(set.intersection, sets) 
print(common) # Output: {2, 3}
```
### Classes
A Python class is a blueprint for creating objects that bundles data (attributes) and functions (methods) together into one reusable structure.

You define a class using the class keyword, followed by a capitalized name (PascalCase).

All classes have a built-in method called `__init__()`, which is always executed when the class is being initiated.

The `__init__()` method is used to assign values to object properties, or to perform operations that are necessary when the object is being created.

Without the `__init__()` method, you would need to set properties manually for each object.
```
Class Dog: # Class attribute (shared by all instances) 
    species = "Canine" 

# Constructor method to initialize instance attributes 
def __init__(self, name, age): 
    self.name = name # Instance attribute 
    self.age = age # Instance attribute 

# Instance method 
def bark(self): 
    return f"{self.name} says woof!" 

# Creating objects (instances) from the class 
dog1 = Dog("Buddy", 3) 
dog2 = Dog("Max", 5) 

print(dog1.name) # Output: Buddy 
print(dog2.bark()) # Output: Max says woof!
```
The `self` parameter is a reference to the current instance of the class.

It is used to access properties and methods that belong to the class.

Without self, Python would not know which object's properties you want to access.
### Inheritance
Inheritance allows us to define a class that inherits all the methods and properties from another class.

**Parent class** is the class being inherited from, also called base class.

**Child class** is the class that inherits from another class, also called derived class.
```
class Animal:
    def eat(self):
        print("Eating...")

class Dog(Animal):  # Dog inherits from Animal
    def bark(self):
        print("Woof!")

dog = Dog()
dog.eat()   # Eating...
dog.bark()  # Woof!
```
`Animal` is the parent class, and `Dog` is the child class. When you call `dog.eat()`, Python looks for `eat()` in `Dog` first, then finds it in `Animal`.
## JavaScript
JavaScript is a programming tool that is the backbone of web pages. Where HTML would be the items a user sees when they select a web page, and CSS would be the styling to make the web page display better, JavaScript would be the nervous system that makes things run on the web page.
### Getting Started
If you have an IDE such as VS Code, you can start a new project. JavaScript projects use the `.js` file type.
### Using Console.log on a web page
Open https://www.google.com/ on your browser. Press F12. You should now see something like this:  
![Google with Developer Tools](DeveloperTools.jpg)
The bottom part is the Developer Tools. This allows you to view everything on a web page. The first tab shows the actual HTML code used for the web page. Click the Console tab, the second tab. You now have a console.log space where you can write simple JavaScript code. 
Instead of Python’s print command, you can use console.log or alert to display text.
![Alert Box](AlertBox.jpg)
### Literals
A literal in JavaScript is a value written in the source code. A literal can be a number, string, Boolean and so on.
* String
* Templates
* Numeric 
> There is no difference between an integer and float in JavaScript
* Boolean
* Array
* Object - Standalone data structure that stores a collection of related data and functionally as key-value pairs.
* RegExp - A sequence of characters that defines a search pattern in text.
### Variables
Like Python, JavaScript uses variables to reference a value. For JavaScript, a variable name assigns a *space in the code for that value*. What this means is that, at it’s simplest, if you make a copy of a variable and make a change to the copy, the change will also happen to the original variable value.
```
let a = 5
let b = a
b = 10
// a now equals 10.
```
### Declaring variables
There are three ways to declare a variable in JavaScript:
* var
* let
* const

`va`r and `let` allow the variable value to change. `const` means that the value cannot be reassigned. 
> Before 2015, `var` was the only way to assign a variable that can change. The difference between them will be discussed shortly.
### Comments

You can use one line or multi-line comments in a JavaScript program.

`// This is a one-line comment.   `

`// Anything to the right of the double-slash is a comment.`
```javascript
/* This is a multi-line comment.
This comment will only end when the closing tag is used. */
```
### Operators
Similar to Python, arithmetic operators work the same way. An equal sign is used to assign a value to a variable.
`let a = 3 + 5 // 8`

Some arithmetic operators, such as multiplication/division/remainder, take precedence over other operators (addition/subtraction). When the arithmetic operators have the same precedence, the operators are read left to right.
### Strings
A string type is a sequence of characters. Template literals are string literals that allow a more powerful way to define strings, using the backtick:

``const test = `something` ``  
Using template literals you can perform string substitution with `${}`, embedding the result of any JS expression:  
` let message = ‘These lessons are really ${test}’`
### Writing code in JavaScript
Every statement in a JavaScript program is optionally terminated using semicolons.  
JavaScript is case sensitive. For example, a variable named `something` is different from `Something`.
### Comparison operators
Like Python, you can use comparison operators to compare two values. The result will be either true or false.
* **Strict equality**: `5 === 5` → true
* **Strict inequality**: `5 !== '5'` → true
* **Greater than**: `7 > 5` → true
* **Less than**: `7 < 5` → false
* **Greater than or equal to**: `5 >= 5` → true
* **Less than or equal to**: `5 <= 7` → true

JavaScript also has `==` and `!=`. These operators can convert a value to another type before comparing. Use `===` and `!==` by default so that a string such as '5' stays a string during the comparison.
```
console.log(5 == '5')   // true
console.log(5 === '5')  // false
```
A single `=` assigns a value. `===` checks whether two values are strictly equal.
### Logical operators
Like Python, JavaScript can combine conditions. Where Python uses `and`, `or`, and `not`, JavaScript uses `&&`, `||`, and `!`.
```
const age = 20
const hasTicket = true
console.log(age >= 18 && hasTicket)  // true
console.log(age < 18 || hasTicket)   // true
console.log(!hasTicket)             // false
```
A condition can also use a value directly. `false`,`0`, `0n`, `''`, `null`, `undefined`, and `NaN` are common **falsy values**. 
> A falsy value is any value that coerces to false when evaluated in a boolean context (like an if statement). In JavaScript, everything else is truthy.  
You might expect an empty array to behave like an empty list in Python, but `[]` is truthy in JavaScript. Use `items.length === 0` to check whether an array is empty.

### Arrays
Arrays work the same in JavaScript as they do for Python.  
`const a = [1, 2, 3]`

* **length**: Use `length` to get the length of an array:
` a.length // 3`
* **spread operator**: 
When you use a spread operator `[...arrayName]`, it expands the contents of the original array. 
For example:  
```javascript
const fruits = ['banana', 'pear', 'apple']
const morefruits = [...fruits]
console.log(morefruits)
// [ 'banana', 'pear', 'apple' ]
```
* **push()**: Use the `push()` operator to append a value to the end of an array. You can add multiple items to an array using this method.
```javascript
fruits.push('mango')
console.log(fruits)
// [ 'banana', 'pear', 'apple', ‘mango’ ]
```
* **unshift()**: To add a value to the beginning of an array, use unshift(). You can add multiple items to an array using this method.
```javascript
fruits.unshift('orange')
fruits // [ 'orange', 'banana', 'pear', 'apple', ‘mango’ ]
```
* Removing items from an array: 
  * **pop()** removes the last item on an array.
  * **shift()** removes the first item of an array.
  * **splice()** removes an item from an array at a specific index.  
  The format of splice is `splice(start, deleteCount, replaceItem)`.  
    * `start` defines the index value to start.  
    * `deleteCount` defines the amount of items to be deleted.  
    * `replaceItem` defines the values to be replaced in its place. 

> A simple way to add items to an array starting from a specific index number would be to use 0 as `deleteCount`. For example: `fruits.splice(1, 0, “Cherry”, “Pear”)`.
* **Multi-dimensional arrays**  
Like Python, it is possible to create multi-dimensional arrays. A two-dimensional array can be imagined like a series of rows and columns.  
A three-dimensional array is like a stack of grids. Each grid has rows and columns, and the third dimension tells you which layer of the stack to look at.  
Think of a spreadsheet workbook with several sheets. To find a cell, you need three pieces of information: sheet, row, and column. You could write that as `data[layer][row][column]`. For example, `data[1][0][2]` gets the value from the second layer, first row, and third column, because the code starts counting at zero.
```javascript
const matrix = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9]
]

matrix[0][0] // 1
matrix[2][0] // 7
```
* **Filling in an array**  
You can fill in an array with a specified length and a value for each of the items in an array as follows:  
`const b = Array(12).fill(0)`  
This initializes an array of 12 elements, and fills each element with the number 0.
* **Array destructuring**  
To get a list of the values in an array, you can do so in the following manner:
```javascript
const list = [1, 2, 3, 4, 5]
const [first, second, third, fourth, fifth] = list
```  
You can also use a **spread operator** to make a new array with values from the original array.
```javascript
const list = [1, 2, 3, 4, 5]
const [first, second, ...others] = list
```  
`others` is an array containing [3, 4, 5].
* **includes()**  
You can check if an array contains a value using the `includes()` method.
```javascript
const list = [1, 2, 3, 4]
list.includes(1) // true
list.includes(5) // false
```
### Conditionals
#### if, else if, and else
Where Python uses `elif`, JavaScript uses `else if`. Put the condition inside parentheses and the code to run inside curly braces.
```javascript
const score = 82
if (score >= 90) {
  console.log('Excellent')
} else if (score >= 60) {
  console.log('You passed')
} else {
  console.log('Try again')
}
```
JavaScript checks the conditions from top to bottom and runs the first matching block.
#### switch
Use switch when you want to check one value against several possible matches. Use `break` to exit the switch after a case runs. Without it, execution continues into the next case.
```javascript
const drink = 'coffee'
switch (drink) {
  case 'coffee':
    console.log('Making coffee')
    break
  case 'tea':
    console.log('Making tea')
    break
  default:
    console.log('Drink unavailable')
}
```
#### The ternary operator
You can use a ternary expression to choose between two values. The value after `?` is used if the condition is true. The value after `:` is used otherwise.
```javascript
const age = 20
const ticketType = age >= 18 ? 'Adult' : 'Child'
console.log(ticketType)  // Adult
```
### Loops
#### for
A regular for loop has three parts. First, you set the starting value. Then you specify how long the loop should continue. Finally, you specify what changes after each iteration.
```javascript
const fruits = ['banana', 'pear', 'apple']
for (let i = 0; i < fruits.length; i++) {
  console.log(i, fruits[i])
}
// 0 banana
// 1 pear
// 2 apple
```
Here, `i` is the index. Starting at 0 lets you access the first item with `fruits[0]`. The condition uses `<` because the last index is fruits.length `-1`.
#### for...of
If you only need the values, use for...of. This works like looping through a list with for fruit in fruits in Python.
```javascript
const fruits = ['banana', 'pear', 'apple']
for (const fruit of fruits) {
  console.log(fruit)
}
// Output:
banana
pear
apple
```
#### while
A while loop continues as long as a condition is **true**. In this example, `count++` increases count by one so the loop can eventually stop.
```javascript
let count = 1
while (count <= 3) {
  console.log(count)
  count++
}
// Output:
1
2
3
``` 
Inside a loop, `break` ends the loop and continue skips the rest of the current iteration.
### Functions
A function lets you write a piece of code once and use it again with different values. The names in the function definition are parameters. The values you pass in are arguments.
```javascript
function greet(name = 'there') {
  return `Hello, ${name}!`
}
console.log(greet('Barry'))  // Hello, Barry!
console.log(greet())         // Hello, there!
```
`return` gives a value back to the code that called the function. `console.log()` displays a value in the console. If a function reaches the end without returning a value, the caller receives undefined.  
#### Arrow function
You can also write a short function using an arrow function, `=>`.  
An arrow function is a compact way to write a function in JavaScript using =>. When the function body is a single expression without braces, JavaScript automatically returns its result.
```js
const double = number => number * 2
console.log(double(5))  // 10
```
If you add curly braces and want to send a result back, include `return`.
```js
const double = number => {
  return number * 2
}
```
#### Arrays and functions
JavaScript has several array methods that take a callback, which is a function you pass to another function or method. `map()` and `filter()` work much like the Python functions with the same names. The JavaScript array methods return arrays directly.
```js
const numbers = [1, 2, 3, 4, 5]
numbers.forEach(number => console.log(number))   // Prints each number
console.log(numbers.map(number => number * 2))  // [2, 4, 6, 8, 10]
console.log(numbers.filter(number => number > 3)) // [4, 5]
console.log(numbers.find(number => number > 3))  // 4
console.log(numbers.some(number => number > 3))  // true
console.log(numbers.every(number => number > 3)) // false
```
Below are different methods using the same array:
<pre><code>
const numbers = [1, 2, 3, 4];

// Run a function once for each item in an array.
numbers.forEach(n => console.log(n)); // Prints 1, 2, 3, and 4 on separate lines

//Transform each item and return a new array of the results.
myMap = numbers.map(n => n * 2); 
console.log(myMap); // Returns [2, 4, 6, 8]

// Return a new array containing every item that passes a test.
myFilter = numbers.filter(n => n > 2); 
console.log(myFilter); // Returns [3, 4]

// Returns the first item that passes a test, or undefined if none do.
myFind = numbers.find(n => n > 2); 
console.log(myFind);// Returns 3, the first match.

// Return true if at least one item passes a test.
mySome = numbers.some(n => n > 3); 
console.log(mySome); // Returns true because at least one number is greater than 3.

// Return true if all items pass a test.
myEvery = numbers.every(n => n > 3); 
console.log(myEvery) // Returns false because only one number is greater than 3

// Combine items into a single result by updating an accumulator as it goes.
myCombine = numbers.reduce((sum, n) => sum + n, 0); 
console.log(myCombine); // Returns 10 by adding each number to a running total that starts at 0.
</code></pre>
Use `reduce()` when you want to combine the items in an array into one result. The accumulator holds the result so far.
```js
const prices = [7, 12, 10]
const total = prices.reduce((sum, price) => {
  return sum + price
}, 0)
console.log(total)  // 29
```
If you use curly braces with `reduce()`, remember to return the updated accumulator. The next iteration uses that returned value as its sum.
#### slice(), splice(), and sort()
* **slice()** returns a portion of an array. The ending index is excluded. **splice()** changes the original array and returns the removed items.
```js
const fruits = ['banana', 'pear', 'apple', 'mango']
console.log(fruits.slice(1, 3)) // ['pear', 'apple'] - Starts at index 1, goes until index 3.
console.log(fruits.splice(1, 1, 'kiwi')) // ['pear'] - Starts at index 1, removes 1 item and swaps it for 'kiwi'
console.log(fruits) // ['banana', 'kiwi', 'apple', 'mango']
```
**sort()** changes the original array too. When sorting numbers, pass a comparison function because the default sort compares values as strings. You can copy the array first if you still need the original order.
```js
const numbers = [10, 2, 30]
const sorted = [...numbers].sort((a, b) => a - b) // The spread operator fills in sorted with the values from array numbers.
console.log(sorted)   // [2, 10, 30]
console.log(numbers)  // [10, 2, 30]
```
### Objects
A JavaScript object stores named properties. You can think of a plain object as similar to a Python dictionary.
```js
const movie = {
  title: 'Jaws',
  year: 1975,
  genre: 'Thriller'
}

console.log(movie.title)    // Jaws
console.log(movie['year'])  // 1975
const property = 'genre'
console.log(movie[property])  // Thriller
```
Use dot notation when you know the property name as you write the code. Use brackets when the property name comes from a variable. `movie.property` would look for a property literally called property.
#### Changing and copying an object
You can change the properties of an object declared with `const`. The part that `const` protects is the variable assignment itself.
```js
const original = { title: 'Jaws', year: 1975 }
const sameMovie = original
const copy = { ...original }
sameMovie.year = 2000
console.log(original.year)  // 2000
console.log(copy.year)      // 1975
```
`sameMovie` and `original` each refer to the same object. The spread operator `{ ...original }` makes a shallow copy, which means it copies the top-level properties. If a property contains another object or array, both copies still refer to that nested value.
 #### Working with object properties
```js
const movie = { title: 'Jaws', year: 1975 }
console.log(Object.keys(movie))    // ['title', 'year']
console.log(Object.values(movie))  // ['Jaws', 1975]
console.log(Object.entries(movie)) // [['title', 'Jaws'], ['year', 1975]]
for (const [key, value] of Object.entries(movie)) {
  console.log(key, value)
}

const { title, year } = movie
console.log(title, year)  // Jaws 1975
```
`Object.entries()` gives you an array of [key, value] pairs. `Object.fromEntries()` does the reverse. The last example uses object destructuring to get properties by name.

#### Optional chaining and default values
Use `?.` if a property might be missing. Use `??` to supply a default when a value is null or undefined.
```js
const movie = { title: 'Jaws', rating: 0 }
console.log(movie.director?.name ?? 'Unknown')  // Unknown
console.log(movie.rating ?? Unrated') // 0
```
The 0 is kept because `??` only looks for null or undefined. `||` would use the fallback for 0 as well.
### Object-oriented programming
A class gives you a way to create several objects with the same set of properties and methods. `constructor()` runs when you create an object with `new`. In this example, `this` refers to the object you are creating or calling the method on.
```js
class Animal {
  constructor(name) {
    this.name = name
  }
  eat() {
    return `${this.name} is eating.`
  }
}

class Dog extends Animal {
  bark() {
    return 'Woof!'
  }
}

const dog = new Dog('Max')
console.log(dog.eat())   // Max is eating.
console.log(dog.bark())  // Woof!
```

`Dog` inherits the constructor and the `eat()`  method from `Animal` in this example. If you give `Dog` its own constructor, use `super(...)` to call the parent constructor before using this.  
Two other class features you may see are **getters**, which let you access a calculated value like a property, and **static** methods, which you call on the class itself.
### Scope and hoisting
**Scope** tells you where a variable can be used. `let` and `const` are *block-scoped*, so a variable declared inside an `if` block is available ***only*** inside that block. `var` is *function-scoped* when declared inside a function.
```js
if (true) {
  let message = 'Inside the block'
  console.log(message)  // Inside the block
}
console.log(message)  // ReferenceError
```
**Hoisting** describes how JavaScript handles declarations before running the code in a scope. A function declaration can be called earlier in the same scope. A `var`variable reads as `undefined` before its assignment. Accessing a `let` or `const` variable before its declaration runs throws an error. A simple habit is to declare variables before using them.
### The DOM and events
The DOM, or **Document Object Model**, is the browser’s representation of the page as a tree of objects.  When a browser loads a page, it turns tags, text, and attributes into connected nodes — like document, `<html>`, `<body>`, headings, paragraphs, and buttons.  
 Changes made through the DOM update what appears in the browser without editing the original HTML file on the server.   
You can use JavaScript to select an element, read or change it, and respond to events such as a click.

As described above in the section about HTML, CSS and JabaScript, suppose `index.html` contains the following:
```html
<button id="greet">Say hello</button>
<p id="message"></p>
<script src="app.js" defer></script>
```
In `app.js`, you can add:
```
const button = document.querySelector('#greet')
const message = document.querySelector('#message')
button.addEventListener('click', () => {
  message.textContent = 'Hello!'
})
```
**querySelector()** takes a CSS selector and returns the *first* matching element, or null if there is no match.  
**addEventListener()** tells the browser what to do when the event happens.  
`defer` lets the browser parse the HTML before running the external script.
#### Forms
DOM Forms let you access, read, validate, and dynamically control HTML <form> elements and their inputs using JavaScript.  
A DOM form is an HTML `<form>` that JavaScript can read and interact with through the Document Object Model (DOM). A typical workflow is to find the form, read its inputs, and handle what happens when the user submits it.
1. DOM forms
    ```html
    <form id="signup-form">
    <label for="username">Username</label>
    <input id="username" name="username" type="text" required minlength="3">

    <label for="email">Email</label>
    <input id="email" name="email" type="email" required>

    <button type="submit">Sign up</button>
    <button type="reset">Clear</button>

    <p id="form-message" role="status"></p>
    </form>
    ```
    Each input has two identifiers with different jobs.
    * `id` identifies the element in the page. The label’s for attribute matches it, so clicking the label focuses the input.
    * `name` identifies the field in the submitted data. JavaScript can also use it to find a field within a form.
    * `type` tells the browser what kind of input to expect. Here, `type="email"` also enables basic email format validation.
2. Accessing forms and inputs
    ```js
    const form = document.querySelector("#signup-form");

    const usernameInput = form.elements.namedItem("username");
    const emailInput = form.elements.namedItem("email");

    console.log(usernameInput.value);
    console.log(emailInput.value);
    document.querySelector() finds the form by its id. form.elements.namedItem() looks for a control inside that form by its name or id. You can also select an input directly with document.querySelector("#email").
    ```
    Read `.value`` when you need the current value, usually inside an event handler. If you read it when the page first loads, you’ll get whatever was in the field at that moment.
3. Common methods and properties
    * **input.value**: Reads or sets the current value as a string.
    * **input.checked**: Reads or sets whether a checkbox or radio button is selected.
    * **input.disabled**: Reads or sets whether the user can interact with the input.  Disabled fields are omitted from submitted form data.
    * **form.elements**: Gives you the controls associated with the form.
    * **new FormData(form)**: Collects the form’s submitted values so you can retrieve them by name, such as `data.get("email")`.
    * **form.reset()**: Restores the fields to their initial values. If they started empty, it clears them.
    * **form.checkValidity()**: Returns true if the form passes its validation rules.
    * **form.reportValidity()**: Checks the rules and asks the browser to show validation messages if any fields fail.
4. Handling events and validation
    Listen for submit on the form so the same code runs whether the user clicks Sign up or presses Enter. Place this script after the HTML form, or load it as an external script with defer.
    ```js
    const form = document.querySelector("#signup-form");
    const usernameInput = form.elements.namedItem("username");
    const message = document.querySelector("#form-message");

    form.addEventListener("submit", (event) => {
    event.preventDefault(); // Keep the browser from submitting and navigating away.

    const data = new FormData(form);
    const username = data.get("username").trim();

    // Apply the length rule after removing spaces from both ends.
    if (username.length < 3) {
        message.textContent = "Enter a username with at least three characters.";
        usernameInput.focus();
        return;
    }

    message.textContent = `Thanks, ${username}! Your form passed validation.`;
    });

    form.addEventListener("reset", () => {
    message.textContent = "";
    });
    ```  
    The browser checks `required`, `minlength`, and the `email` format before the submit handler runs. If a field fails, the browser shows its own message and the handler doesn’t run. The JavaScript adds a rule that HTML alone doesn’t capture here. For example, "  A" has three characters as typed, but only one after `.trim()`.

    Two other events are useful when you want feedback before submission.
    - `input` fires as the user changes a field, which is useful for a live character count.
    - `change` fires when a change is committed, such as when the user selects an option or leaves a text field after editing it.  

    This example validates the form in the browser and displays a message. If you connect it to an API, validate the data on the server too, since requests can reach the API without going through the form.
### Errors and exceptions
To test against failures and to handle the failure, use `try`, `catch`, and `throw`. They  work together to handle runtime errors gracefully without crashing your entire program.
* **try**: Defines a block of code to run and test for errors. If an error occurs, execution stops immediately and jumps to the catch block.
* **catch**: Defines a block of code that runs only if an error is thrown inside the try block. It receives the error object so you can inspect or recover from it.
* **throw**: Manually creates and raises a custom error. You can throw any value (strings, numbers, objects), though throwing an Error instance is best practice because it captures a stack trace.
* **finally (Optional)**:. Runs after try and catch complete, regardless of whether an error occurred. It is typically used for cleanup tasks like closing files or hiding loading spinners.
```js
function divide(a, b) {
  if (b === 0) {
    // Manually trigger an error
    throw new Error("Cannot divide by zero.");
  }
  return a / b;
}

try {
  // Code that might fail
  const result = divide(10, 0);
  console.log(result); // This line is skipped
} catch (error) {
  // Handle the failure
  console.error("Caught an error:", error.message); // "Caught an error: Cannot divide by zero."
} finally {
  // Always runs
  console.log("Operation finished.");
}
```
If you get an error in the console, check its type, message, and line number. A `ReferenceError` often means that JavaScript cannot find a variable. A `TypeError` can happen when you try to use a value in a way it does not support, such as reading `.value` from null.

### Asynchronous programming and the event loop
Some operations take time, such as waiting for a timer or getting data from a server. JavaScript can start that work and continue running other code while it waits.  
A Promise represents an operation that may finish successfully or fail later. You can handle a promise with `.then()` and `.catch()`, or with `await` and `try...catch` inside an async function.
```js
console.log('First')
setTimeout(() => {
  console.log('Third')
}, 0)

console.log('Second')
```
The output is First, Second, then Third. A delay of 0 means the timer callback can run once the current code has finished and the event loop can run it. It still has to wait for `console.log('Second')`.

### JavaScript vs. Python - The main differences

| Concept | Python | JavaScript |
| --- | --- | --- |
| Primary uses | Backend development, automation, data science, AI and machine learning | Frontend development, backend development and interactive web applications |
| File extension | `.py` | `.js` |
| Print output | `print(x)` | `console.log(x)` |
| Variable declaration | `x = 5` | `let x = 5` |
| Constant declaration | `PI = 3.14` (convention only) | `const PI = 3.14` |
| Code blocks | Indentation | Curly braces `{}` |
| Statement termination | Newline | Semicolon (usually optional) |
| Single-line comment | `# Comment` | `// Comment` |
| Naming convention | `snake_case` | `camelCase` |
| Data typing | Dynamic | Dynamic |
| Numerical types | `int`, `float`, `complex` | `Number`, `BigInt` |
| Boolean true | `True` | `true` |
| Boolean false | `False` | `false` |
| No value | `None` | `null` or `undefined` |
| String concatenation | `"Hi " + name` | `"Hi " + name` |
| String repetition | `"*" * 5` | `"*".repeat(5)` |
| String interpolation | `f"Hi {name}"` | `` `Hi ${name}` `` |
| String length | `len(name)` | `name.length` |
| Convert to string | `str(x)` | `String(x)` |
| Convert to integer | `int(x)` | `parseInt(x, 10)` |
| Convert to floating-point number | `float(x)` | `parseFloat(x)` |
| Check data type | `type(x)` | `typeof x` |
| List / array | `arr = [1, 2, 3]` | `const arr = [1, 2, 3]` |
| List / array length | `len(arr)` | `arr.length` |
| First element | `arr[0]` | `arr[0]` |
| Last element | `arr[-1]` | `arr.at(-1)` |
| Add element to end | `arr.append(x)` | `arr.push(x)` |
| Add element to beginning | `arr.insert(0, x)` | `arr.unshift(x)` |
| Remove last element | `arr.pop()` | `arr.pop()` |
| Remove first element | `arr.pop(0)` | `arr.shift()` |
| Remove element by index | `arr.pop(2)` | `arr.splice(2, 1)` |
| List / array slicing | `arr[1:4]` | `arr.slice(1, 4)` |
| Check membership | `x in arr` | `arr.includes(x)` |
| Find element index | `arr.index(x)` | `arr.indexOf(x)` |
| Sort numbers | `arr.sort()` | `arr.sort((a, b) => a - b)` |
| Reverse elements | `arr.reverse()` | `arr.reverse()` |
| Shallow copy | `arr.copy()` | `[...arr]` |
| Combine lists / arrays | `arr1 + arr2` | `[...arr1, ...arr2]` |
| Unpacking / spread | `*arr` | `...arr` |
| Map | `list(map(lambda x: x * 2, arr))` | `arr.map(x => x * 2)` |
| Filter | `list(filter(lambda x: x > 10, arr))` | `arr.filter(x => x > 10)` |
| Reduce | `reduce(lambda a, b: a + b, arr, 0)` | `arr.reduce((a, b) => a + b, 0)` |
| Check if any element matches | `any(x > 10 for x in arr)` | `arr.some(x => x > 10)` |
| Check if every element matches | `all(x > 10 for x in arr)` | `arr.every(x => x > 10)` |
| List comprehension | `[x * 2 for x in arr]` | `arr.map(x => x * 2)` |
| Dictionary / object | `person = {"name": "John"}` | `const person = {name: "John"}` |
| Access dictionary / object property | `person["name"]` | `person.name` or `person["name"]` |
| Safely get a property | `person.get("name")` | `person.name` |
| Get keys | `person.keys()` | `Object.keys(person)` |
| Get values | `person.values()` | `Object.values(person)` |
| Get key-value pairs | `person.items()` | `Object.entries(person)` |
| Add or update a property | `person["age"] = 30` | `person.age = 30` |
| Remove a property | `del person["age"]` | `delete person.age` |
| Check if a key exists | `"name" in person` | `Object.hasOwn(person, "name")` |
| Create a set | `set([1, 2, 3])` | `new Set([1, 2, 3])` |
| Logical AND | `and` | `&&` |
| Logical OR | `or` | `\|\|` |
| Logical NOT | `not` | `!` |
| Equality | `==` | `===` (preferred) |
| Inequality | `!=` | `!==` (preferred) |
| Exponentiation | `2 ** 3` | `2 ** 3` |
| Increment | `x += 1` | `x++` or `x += 1` |
| Decrement | `x -= 1` | `x--` or `x -= 1` |
| Conditional statement | `if x > 5:` | `if (x > 5) {}` |
| Else if | `elif` | `else if` |
| Ternary operator | `a if condition else b` | `condition ? a : b` |
| Loop over values | `for x in arr:` | `for (const x of arr) {}` |
| Loop over indexes | `for i in range(len(arr)):` | `for (let i = 0; i < arr.length; i++) {}` |
| Loop over indexes and values | `for i, x in enumerate(arr):` | `for (const [i, x] of arr.entries()) {}` |
| While loop | `while x < 5:` | `while (x < 5) {}` |
| Function declaration | `def my_func():` | `function myFunc() {}` |
| Anonymous function | `lambda x: x * 2` | `x => x * 2` |
| Default parameter | `def greet(name="Guest"):` | `function greet(name = "Guest") {}` |
| Variable-length arguments | `def func(*args):` | `function func(...args) {}` |
| Return value | `return x` | `return x` |
| Class declaration | `class Person:` | `class Person {}` |
| Constructor | `__init__(self)` | `constructor()` |
| Current object reference | `self` | `this` |
| Inheritance | `class Dog(Animal):` | `class Dog extends Animal {}` |
| Create an object instance | `person = Person()` | `const person = new Person()` |
| Exception handling | `try / except / finally` | `try / catch / finally` |
| Raise an exception | `raise ValueError("Error")` | `throw new Error("Error")` |
| Import a module | `import math` | `import ... from ...` |
| Package manager | pip | npm |
| Dependency file | `requirements.txt` or `pyproject.toml` | `package.json` |
| Asynchronous function | `async def fetch_data():` | `async function fetchData() {}` |
| Await asynchronous operation | `await fetch_data()` | `await fetchData()` |
| Make HTTP requests | Requests / HTTPX | Fetch API / Axios |
| Parse JSON | `json.loads(data)` | `JSON.parse(data)` |
| Convert to JSON | `json.dumps(data)` | `JSON.stringify(data)` |
| Common web frameworks | Django, Flask, FastAPI | Express, Next.js |
| Common UI tools | Tkinter, Streamlit | React, Vue, Angular |
| Common testing tools | pytest, unittest | Jest, Vitest, Cypress, Playwright |
| Machine learning libraries | NumPy, pandas, PyTorch, scikit-learn | TensorFlow.js, Transformers.js |
| Browser DOM manipulation | Not natively supported | `document.querySelector()` |
| Execution environment | Python interpreter | Web browser or runtime such as Node.js |

#### Important behavioral differences
There are several differences between Python and JavaScript that go beyond syntax. These are particularly important when debugging applications.

| Value | Python | JavaScript |
| --- | --- | --- |
| Zero | Falsy | Falsy |
| Nonzero number | Truthy | Truthy |
| Empty string (`""`) | Falsy | Falsy |
| Non-empty string | Truthy | Truthy |
| Empty list / array (`[]`) | Falsy | Truthy |
| Empty dictionary / object (`{}`) | Falsy | Truthy |
| Empty set | Falsy | Truthy |
| `None` / `null` | Falsy | Falsy |
| `undefined` | Not applicable | Falsy |
| NaN | Truthy | Falsy |
| Boolean false | Falsy | Falsy |
| Boolean true | Truthy | Truthy |


| Concept | Python | JavaScript |
| --- | --- | --- |
| Block scope | Variables declared inside an `if` or `for` block remain accessible in the surrounding scope once assigned. | Variables declared using `let` or `const` are limited to their enclosing block. |
| Constants | Uppercase variable names indicate constants by convention. | `const` prevents reassignment of the variable binding. |
| Mutable constants | No general built-in enforcement of constants. | Objects and arrays declared with `const` can still be modified. |
| Negative indexing | Supported directly using `arr[-1]`. | Use `arr.at(-1)`; `arr[-1]` does not retrieve the last element. |
| Invalid array index | Raises an `IndexError`. | Normally returns `undefined`. |
| Missing dictionary / object key | Bracket access raises `KeyError`; `.get()` returns `None` by default. | Returns `undefined` for a missing property. |
| Equality comparison | `==` compares values according to Python's equality rules. | `==` permits type coercion; `===` avoids type coercion. |
| Comparing lists / arrays | Lists with equal contents compare as equal. | Distinct arrays are not strictly equal, even when their contents match. |
| Looping with `in` | Iterates through list values or dictionary keys. | `for...in` iterates through enumerable property names, including array index strings. |
| Looping with `of` | No direct equivalent keyword. | `for...of` iterates through the values of an iterable. |
| Default sorting | Numbers are sorted numerically. | Elements are sorted as strings unless a comparison function is supplied. |
| Map and filter | Return iterators that can be converted into lists. | Return new arrays. |
| Integer division | `7 // 2` returns `3`. | `Math.floor(7 / 2)` returns `3`. |

> Python's `reduce()` requires `from functools import reduce` before use. Also, Python's `int()` and `float()` do not behave exactly like JavaScript's `parseInt()` and `parseFloat()` when processing invalid or partially numeric strings.

### API
An **API** (Application Programming Interface) is a set of rules that lets one piece of software communicate with another. For example, a movie website can use a web API to request a list of comedies from a server and display the results. The browser sends an HTTP request to a URL called an **endpoint**, and the server sends back a response, often in **JSON**.  
The following are the most often used API calls:
* **GET**: Read data from a website.
* **POST**:	Create something for a website database.
* **PUT**:	Replace the resource at a URL.
* **DELETE**: Remove something from the URL datavbase.
#### endpoint
An endpoint is a specific URL where you send a request to a web API. For example, sending GET /api/movies/42 asks the API for the movie with ID 42.
#### JSON
JSON stands for JavaScript Object Notation. It’s a text format for storing and sharing structured data. Web APIs often use it to send data, such as movie details, from a server to a JavaScript application.
```json
{
  "id": 42,
  "title": "The Princess Bride",
  "genres": ["Adventure", "Comedy"],
  "available": true,
  "rating": null
}
```
JSON supports objects, arrays, strings, numbers, booleans (true and false), and null. Object keys and strings must use double quotes. Comments and trailing commas are invalid.
```js
const text = '{"title": "The Princess Bride", "id": 42}';

// Convert JSON text into a JavaScript object.
const movie = JSON.parse(text);
console.log(movie.title); // The Princess Bride

// Convert the JavaScript object back into JSON text.
const jsonText = JSON.stringify(movie);
```
#### fetch()
`fetch()` is a built-in JavaScript function that sends an HTTP request. You give it a URL, and it uses GET by default. It returns a **Promise** that resolves to a **Response** object once the server’s status and headers arrive. You can then read the response body.
```js
async function getMovie() {
  // Send a GET request to the movie API.
  const response = await fetch('/api/movies/42');

  // Check the HTTP status before reading the body.
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`);
  }

  // Read and parse the JSON body.
  const movie = await response.json();
  console.log(movie.title);
}

getMovie().catch(error => console.error(error.message));
```
The ***first*** `await` gets the response. The ***second*** await reads its body and converts the JSON into a JavaScript value. A network failure can reject the `fetch()` promise, but an HTTP error like 404 still produces a Response, which is why you check response.ok.
### Common built-in tools:
* **Number()**: A built-in function that converts a given value into a numeric primitive  
` Number('42')  // 42`
* **Number.isNaN()**: Checks if a value is a number or not.  
`Number.isNaN(Number('abc')) // true because the conversion produced NaN`
* **Math.round()**: Rounds a number to its nearest round number.  
`Math.round(4.6) // 5`
* **Math.floor()**:  Always rounds a number down and returns the largest integer less than or equal to the given input.  
` Math.floor(4.9)  // 4`
* **Math.random()**: Returns a number from 0 up to, but excluding, 1.  
    ```js
    myNum = Math.random();
    console.log(myNum); // 0.6312331225516274
    ```
* **JSON.parse()**: Parses a JSON-formatted string and converts it into a native JavaScript value or object.  
    ```js
    const jsonString = '{"name": "Alex", "age": 30, "isAdmin": false}';
    const user = JSON.parse(jsonString);

    console.log(user.name); // "Alex"
    console.log(user.age);  // 30
    ```
* **JSON.stringify()**: Converts a JavaScript value (usually an object or array) into a JSON-formatted string
    ```js
    const user = { name: "Alex", age: 28, isAdmin: false };
    const jsonString = JSON.stringify(user);

    console.log(jsonString); 
    // Output: '{"name":"Alex","age":28,"isAdmin":false}'
    ```
    ```js
    const filteredJson = JSON.stringify(user, ["name", "isAdmin"]);

    console.log(filteredJson); 
    // Output: '{"name":"Alex","isAdmin":false}'
    ```
* **Set**: Stores unique values of any type — whether primitive values or object references. Unlike arrays, a Set automatically ignores duplicate entries and preserves the insertion order of its elements. You create a Set using the `new Set()` constructor, optionally passing in an iterable like an array.
    ```js
    // Create a Set (duplicates are automatically removed)
    const fruits = new Set(['apple', 'banana', 'apple']);
    console.log(fruits); // Set(2) { 'apple', 'banana' }

    // Add values
    fruits.add('orange');

    // Check if a value exists (returns true/false)
    fruits.has('banana'); // true

    // Remove a value
    fruits.delete('apple');

    // Get the total number of items
    console.log(fruits.size); // 2

    // Remove all items
    fruits.clear();
    ```
* **Map**: Holds key-value pairs and remembers the original insertion order of the keys. Unlike plain JavaScript objects ({}), a Map allows keys of any data type (including objects, functions, and primitives).
    ```js
    const userRoles = new Map();

    // Set key-value pairs
    userRoles.set('Alice', 'Admin');
    userRoles.set('Bob', 'Editor');

    console.log(userRoles.get('Alice')); // 'Admin'
    console.log(userRoles.has('Bob'));   // true
    console.log(userRoles.size);         // 2

    ```
    One thing to watch for is that `+` can add numbers **or** join strings. Input values from a form are *strings*, so convert them before doing arithmetic.
    ```js
    console.log('5' + 2) // '52'
    console.log(Number('5') + 2) // 7
    ```
### ES modules
As a program grows, you can split it into separate files. Use export in the file that provides a function and import in the file that uses it.
```js
// math.js
export function add(a, b) {
  return a + b
}
```
```js
// app.js
import { add } from './math.js'

console.log(add(3, 5))  // 8
```
If you run this in the browser, load the main file with `<script type="module" src="app.js"></script>` and serve the page through a local web server.

### RegExp - Regular expressions
A regular expression, or RegExp, describes a pattern to look for in a string. Use `.test()` when you want a true or false answer.
```js
const startsWithThreeDigits = /^\d{3}/

console.log(startsWithThreeDigits.test('123 Main Street'))  // true

console.log(startsWithThreeDigits.test('Main Street 123'))  // false
```
The `/` characters surround the pattern. `^` means the beginning of the string, `\d` means a digit, and `{3}` means three of the preceding item.

## TypeScript
**TypeScript** is an open-source programming language developed by Microsoft that builds on JavaScript by adding a static type system. It supports familiar JavaScript features such as variables, arrays, functions, classes, DOM events, and asynchronous operations, but it also helps developers detect mistakes before their programs run. A TypeScript compiler checks the types and translates TypeScript code into JavaScript, which can then run in a browser or in a runtime such as Node.js. Type annotations are removed during compilation, so they do not validate incoming data at runtime.

For example, JavaScript allows the following call, even though it may produce an unexpected result:

```javascript
function add(a, b) {
  return a + b;
}

console.log(add(5, "10")); // "510"
```

With TypeScript, you can specify that both arguments must be numbers:

```typescript
function add(a: number, b: number): number {
  return a + b;
}

console.log(add(5, 10)); // 15
// add(5, "10"); // Type error
```

The usual development workflow is **TypeScript source (.ts) → type checking and compilation → JavaScript (.js) → execution**. If you already know JavaScript, you do not need to learn a completely new language to get started.

### Getting started
TypeScript files normally use the `.ts` extension. If you have **Node.js** and `npm` installed, you can install the compiler in your project. Run `npm init -y` first if you're starting in a new folder without a `package.json`.
```bash
npm install --save-dev typescript
npx tsc --strict --target es2020 --noEmitOnError app.ts
node app.js
```
The second command checks `app.ts` and generates the file `app.js`. For a project with several files, run `npx tsc --init` to create a `tsconfig.json` file. Set `"strict": true` under `compilerOptions` and use `npx tsc --noEmit` to check the project without generating JavaScript. When you pass a filename directly to **tsc**, it does not use the project settings in `tsconfig.json`.

The snippets below are separate examples. The DOM examples must run in a browser with the corresponding HTML elements present. If you paste several into one file, names such as *Product* and *Employee* may overlap.

### Types, annotations, and inference
A **type** annotation goes after the variable name. If the type is clear from the starting value, TypeScript can usually work it out. This is called *type inference*.
```typescript
let city = "Jerusalem";          // Inferred as string
let population = 1000;          // Inferred as number
const price: number = 99.99;    // Explicit annotation
const product = "Laptop";
console.log(`${product} costs ${price}`);
// city = 42; // Type error
```

| Type | What it means | Example |
| --- | --- | --- |
| `number` | Whole numbers and decimals | `const price: number = 99.99` |
| `string` | Text | `const city: string = "Jerusalem"` |
| `boolean` | true or false | `const active: boolean = true` |
| `object` | A non-primitive value. Use an interface or an object type if you need named properties. | `const user: object = { name: "John" }` |
| `number[]` | An array of numbers. You can also write `Array<number>`. | `const nums: number[] = [1, 2, 3]` |
| `[string, number]` | A tuple with a type for each position | `const person: [string, number] = ["John", 30]` |
| `any` | Lets you use the value without the usual type checks | `let data: any = 100` |
| `unknown` | Accepts any value and requires a check before most uses | `const data: unknown = "Hi"` |
| `void` | A function provides no useful return value | `function log(): void { console.log("Hi"); }` |
| `never` | A value that cannot occur, such as the result of a function that always throws an error. | `function fail(): never { throw new Error("Failed"); }` |
| `null, undefined` | Two values that can represent missing data | `const missing: null = null` |

Use `unknown` when you receive a value and still need to find out what it is. The `typeof` check below is an example of *narrowing*. Inside the block, TypeScript knows the value is a string.
```typescript
function showMessage(data: unknown): void {
  if (typeof data === "string") {
    console.log(data.toUpperCase());
  }
}

showMessage("Hello"); // HELLO
```

### Object types and structural typing

TypeScript checks whether an object has the properties required by its type, rather than requiring it to come from a particular class. This is called **structural typing**.

```typescript
type Movie = {
  title: string;
  year: number;
  rating?: number;
};

const movie: Movie = {
  title: "Amadeus",
  year: 1984,
};

function displayMovie(movie: Movie): string {
  return movie.title + " (" + movie.year + ")";
}

const detailedMovie = {
  title: "Amadeus",
  year: 1984,
  director: "Milos Forman",
};

console.log(displayMovie(detailedMovie)); // Amadeus (1984)
```

The additional director property does not prevent the existing object from satisfying the Movie type. However, TypeScript can report unexpected properties when an object literal is assigned directly to a declared type.

### Arrays and tuples
The array methods from JavaScript still work here. TypeScript checks the types as you use them. For example, `push("four")` is a type error on a `number[]`.
```typescript
const numbers: number[] = [1, 2, 3];
const doubled = numbers.map(number => number * 2);
console.log(doubled); // [2, 4, 6]
```

Use a tuple when each position has a specific meaning. Here, the three numbers are coordinates. The function destructures them into x, y, and z.
```typescript
type Point3D = [number, number, number];

function calculateDistance([x, y, z]: Point3D): number {
  return Math.hypot(x, y, z);
}

const point: Point3D = [3, 8, 12];
console.log(calculateDistance(point).toFixed(2)); // 14.73
```

A TypeScript tuple is still an array in JavaScript. If you want TypeScript to prevent changes to its elements, declare it as `readonly [number, number, number]`.

### Unions, literal types, and intersections
Use the pipe - `|` - when a value can have one of several types. Use `type` to give that combination a name. A type name is used in a type annotation, as in `let customerId: ID`.

```typescript
type ID = string | number;
let customerId: ID = 123;
customerId = "ABC123";

function formatId(id: ID): string {
  if (typeof id === "string") {
    return id.toUpperCase();
  }
  return id.toString();
}

const mixed: (string | number)[] = [1, "Hello", 3];
console.log(formatId(customerId)); // ABC123
```

The parentheses in `(string | number)[]` mean that each array item can be either a string type or a number type. `string | number[]` means the whole value can be a string or an array of numbers.

A literal type limits the value to a specific number, string, or boolean. Joining string literals is useful for commands and status values.

```typescript
type Command = "start" | "stop" | "pause";
const command: Command = "stop";
// const invalid: Command = "restart"; // Type error
```

Use `&` to make a type that must satisfy both sets of requirements. This is called an intersection.

```typescript
type HasName = { name: string };
type HasDepartment = { department: string };
type StaffMember = HasName & HasDepartment;

const tester: StaffMember = { name: "Sarah", department: "QA" };
```

### Type narrowing and type guards

When a variable has several possible types, TypeScript uses checks such as `typeof`, `instanceof`, and `in` to determine which type is safe to use. A discriminated union is especially useful when modeling success and failure.

```typescript
type SearchResult =
  | { status: "success"; answer: string }
  | { status: "error"; message: string };

function displayResult(result: SearchResult): string {
  if (result.status === "success") {
    return result.answer;
  }

  return result.message;
}

console.log(displayResult({ status: "success", answer: "Document found" }));
```

### Null, undefined, and optional chaining

With strict null checking, you must handle values that may be missing. Optional chaining (`?.`) stops when a value is null or undefined. Nullish coalescing (`??`) provides a fallback only when the value is null or undefined.

```typescript
interface User {
  name: string;
  address?: { city: string };
}

const user: User = { name: "Barry" };
console.log(user.address?.city ?? "City not available");
```

Unlike `||`, `??` does not replace valid values such as 0, false, or an empty string.

### Functions
You can put types on the parameters and after the closing parenthesis for the return value. TypeScript can often infer the return type from the function body.
```typescript
function add(a: number, b: number): number {
  return a + b;
}

type MathOperation = (a: number, b: number) => number;
const multiply: MathOperation = (a, b) => a * b;

console.log(add(5, 10));      // 15
console.log(multiply(4, 5)); // 20
```

| Parameter | What it means | Example |
| --- | --- | --- |
| `Optional`	| The caller can leave it out. Inside the function it may be undefined. |	`title?: string` |
| `Default`	| The function supplies a value if the caller omits it or passes undefined.	| `name: string = "Guest"` |
| `Rest` |	The remaining arguments are collected in an array. The rest parameter goes last.	| `...numbers: number[]`|

```typescript
function greet(name = "Guest", title?: string): string {
  return title ? `Hello ${title} ${name}` : `Hello ${name}`;
}

function sum(...numbers: number[]): number {
  return numbers.reduce((total, number) => total + number, 0);
}

console.log(greet());              // Hello Guest
console.log(greet("John", "Dr.")); // Hello Dr. John
console.log(sum(1, 2, 3));         // 6
```

### Function and method overloading
Function and method overloading lets you write several valid ways of calling a function and one implementation that handles them. The caller sees the overload signatures above the implementation.

```typescript
function combine(a: number, b: number): number;
function combine(a: string, b: string): string;
function combine(a: number | string, b: number | string): number | string {
  if (typeof a === "number" && typeof b === "number") {
    return a + b;
  }
  return String(a) + String(b);
}

console.log(combine(5, 10));            // 15
console.log(combine("Hello ", "John")); // Hello John
// combine(5, "10"); // Type error. Neither overload accepts mixed arguments.
```

Class methods can use overloads too. For the calculator class below, a default parameter is enough because the two calls have the same return type and differ only in whether the last argument is supplied.
```typescript
class Calculator {
  multiply(a: number, b: number, c = 1): number {
    return a * b * c;
  }
}

const calculator = new Calculator();
console.log(calculator.multiply(2, 3));    // 6
console.log(calculator.multiply(2, 3, 4)); // 24
```

### Interfaces and type aliases
An interface describes the *properties and methods an object should have*. Use `?` for an optional property and `readonly` for a property that cannot be reassigned through that type.
```typescript
interface Person {
  readonly id: number;
  name: string;
  age?: number;
}

interface Employee extends Person {
  department: string;
}

const employee: Employee = {
  id: 101,
  name: "David",
  department: "QA",
};

employee.name = "Dave";
// employee.id = 102; // Type error
console.log(employee.age ?? "Age unavailable");
```

You can use either **interface** or **type** to describe most plain objects. An interface can extend another interface. A type alias can also give a name to a *union, tuple, or function signature*. For example, `type StringFormat = (text: string, uppercase: boolean) => string` describes a function you could pass around.
A **class** uses implements to check that its instances have the required members. The class still provides the code for those methods.
```typescript
interface Vehicle {
  brand: string;
  start(): void;
  getSpeed(): number;
}

class Car implements Vehicle {
  constructor(public brand: string, private speed: number) {}

  start(): void {
    console.log(`${this.brand} is starting.`);
  }

  getSpeed(): number {
    return this.speed;
  }
}

const car = new Car("Toyota", 120);
car.start();                 // Toyota is starting.
console.log(car.getSpeed()); // 120
```

### Classes
#### Constructors and this
In `this.firstName = firstName`, the name on the right is a parameter passed to the constructor. The name on the left is a property on the object being created. It works much like assigning `self.first_name` in a Python constructor when using ordinary method calls.
```typescript
class Person {
  firstName: string;
  lastName: string;

  constructor(firstName: string, lastName: string) {
    this.firstName = firstName;
    this.lastName = lastName;
  }

  introduce(): string {
    return `My name is ${this.firstName} ${this.lastName}`;
  }
}

const firstPerson = new Person("Barry", "Hammer");
const secondPerson = new Person("John", "Smith");

console.log(firstPerson.introduce());  // My name is Barry Hammer
console.log(secondPerson.introduce()); // My name is John Smith
```

A constructor parameter with `public`, `private`, `protected`, or `readonly` can declare and initialize a property in one step. That is the shorter format used in the **Car** example.

#### Access modifiers and readonly properties
| Modifier | Inside the class | In a subclass | Outside the class |
| --- | --- | --- | --- |
| `public`	| Yes	| Yes	| Yes |
| `protected`	| Yes	| Yes	| No |
| `private`	| Yes	| No	| No |

Class members are `public` by default. Use `protected` when a *child class* needs access and use `private` when the member should be used only inside its own class. TypeScript checks these modifiers during type checking. JavaScript `#privateField` syntax also enforces privacy at runtime.

`readonly` controls reassignment. For example, `constructor(public readonly studentId: number)` lets other code read the ID while TypeScript prevents reassigning it. If a readonly property holds an object, its nested properties can still be mutable.

### Inheritance and overriding
Use `extends` when a *child class* should reuse behavior from a parent class. If the child has its own constructor, call `super()` with the arguments the parent expects before using this. Use `override` when replacing a parent method.
```typescript
class Animal {
  constructor(public name: string) {}

  speak(): void {
    console.log(`${this.name} makes a sound.`);
  }
}

class Dog extends Animal {
  constructor(name: string, public breed: string) {
    super(name);
  }

  override speak(): void {
    console.log(`${this.name} barks!`);
  }
}

const dog = new Dog("Buddy", "Labrador");
console.log(dog.breed); // Labrador
dog.speak();           // Buddy barks!
```

### Static members
A `static` property or method belongs to the class. You use the class name to access it.
```typescript
class Calculator {
  static readonly pi = Math.PI;

  static add(a: number, b: number): number {
    return a + b;
  }
}

console.log(Calculator.pi);
console.log(Calculator.add(5, 10)); // 15
```

### Abstract classes
Use an *abstract class* as a starting point for subclasses. You can put shared code in it and require subclasses to supply certain methods. In this example, each shape has an area, but the calculation depends on the shape.
```typescript
abstract class Shape {
  abstract getArea(): number;

  printArea(): void {
    console.log(`Area: ${this.getArea().toFixed(2)}`);
  }
}

class Circle extends Shape {
  constructor(private readonly radius: number) {
    super();
  }

  override getArea(): number {
    return Math.PI * this.radius ** 2;
  }
}

new Circle(10).printArea(); // Area: 314.16
```
In the above example, a **Circle** instance was created. TypeScript prevents you from creating a **Shape** instance directly.

### Interfaces extending classes
An *interface* can extend the instance type of a class. If that class has a private or protected member, a class implementing the interface needs the member from the same inheritance chain. This is useful to recognize when reading code.
```typescript
class Control {
  protected enabled = false;
}

interface StatefulControl extends Control {
  enable(): void;
}

class Button extends Control implements StatefulControl {
  enable(): void {
    this.enabled = true;
  }
}
```
### Generics
A generic lets you write a function once and keep track of the type passed to it. `T` stands for a type that TypeScript can work out from the argument. This works a bit like reusing a Python function with different input types, with TypeScript also tracking the type of the result.
```typescript
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}

const firstCity = first(["Jerusalem", "Tel Aviv"]); // string | undefined
const firstScore = first([98, 85]);                // number | undefined
```

The `return` type includes undefined because the array can be empty. `readonly T[]` lets the function read from the array and prevents it from changing the array through that parameter.

### Generic constraints

A generic constraint uses `extends` to require certain properties while preserving the original input type.

```typescript
function getLength<T extends { length: number }>(value: T): number {
  return value.length;
}

console.log(getLength("Hello")); // 5
console.log(getLength([10, 20, 30])); // 3
// getLength(42); // Type error
```

### keyof and indexed access types

The `keyof` operator creates a union of the property names of a type. Indexed access types let you retrieve the type of a particular property.

```typescript
interface Product {
  name: string;
  price: number;
}

function getProperty<T, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key];
}

const product: Product = { name: "Laptop", price: 900 };
const productName = getProperty(product, "name"); // string
const price = getProperty(product, "price"); // number
// getProperty(product, "quantity"); // Type error
```

This technique is useful for reusable helpers that work with different object shapes.

### Utility types
Utility types let you create a variation of a type you already have.

| Utility | What it does | Example |
| --- | --- | --- |
|`Pick`	|Keeps selected properties	| `Pick<Product, "id" \| "name">`|
|`Omit`	| Removes selected properties	| `Omit<Product, "id">`|
|`Partial`	| Makes all properties optional	| `Partial<Product>`|
|`Required`	| Makes all properties required	| `Required<Product>`|
|`Readonly`	| Prevents top-level property reassignment through the type	| `Readonly<Product>`|
|`Record`	| Describes an object with the given keys and value type	| `Record<"pending" \| "done", number>`|

```typescript
interface Product {
  id: number;
  name: string;
  price: number;
  description?: string;
}

type ProductUpdate = Partial<Omit<Product, "id">>;
const update: ProductUpdate = { price: 89.99 };
```

This is useful when updating a product. The caller can send only the fields that need changing, and the update type leaves out the ID.

### Enums and constant values

An **enum** defines a named set of *possible values*. String enums are useful for fixed categories, but a union of string literals is often simpler when you only need type checking.

```typescript
enum TestStatus {
  Pass = "Pass",
  Fail = "Fail",
  Blocked = "Blocked",
  NotRun = "Not Run",
}

const testStatus: TestStatus = TestStatus.Pass;
console.log(testStatus); // Pass
```

**Enums** can create JavaScript objects at runtime. A literal union such as `type Status = "Pass" | "Fail"` exists only for type checking. You can also use `as const` to preserve the literal types of values in an object or array.

```typescript
const statuses = ["Pass", "Fail", "Blocked", "Not Run"] as const;
type Status = typeof statuses[number];

const result: Status = "Pass";
// const invalid: Status = "Passed"; // Type error
```

### Type assertions and runtime validation

A type assertion uses `as` to tell the compiler that you know more about the value than it can infer. It does not convert or validate the value. Prefer a runtime check when you receive data from external sources.

```typescript
function isMovie(value: unknown): value is { title: string; year: number } {
  return (
    typeof value === "object" &&
    value !== null &&
    "title" in value &&
    typeof value.title === "string" &&
    "year" in value &&
    typeof value.year === "number"
  );
}

const data: unknown = JSON.parse('{"title":"Amadeus","year":1984}');

if (isMovie(data)) {
  console.log(data.title); // Amadeus
}
```

The return type `value is ...` makes this function a user-defined type guard. This matters when reading JSON, API responses, files, or user input.

### Modules: import and export

Like JavaScript, TypeScript lets you split a program into multiple files. Export values or types from one file and import them where needed.

**math.ts**

```typescript
export function add(a: number, b: number): number {
  return a + b;
}

export type Calculation = { result: number };
```

**app.ts**

```typescript
import { add } from "./math";
import type { Calculation } from "./math";

const calculation: Calculation = { result: add(2, 3) };
console.log(calculation.result); // 5
```

For this standalone Node.js example, compile in a fresh CommonJS project (without `"type": "module"` in package.json).

```bash
npx tsc --strict --target es2020 --module commonjs --noEmitOnError app.ts
node app.js
```

An `import type` is removed from generated JavaScript. Module settings and import paths may differ for browser bundlers or Node.js projects using ES modules.

### Asynchronous functions and API requests

Promises and `async/await` work as in JavaScript. A typed asynchronous function specifies what its promise resolves to. The response should still be validated at runtime.

```typescript
interface Post {
  id: number;
  title: string;
}

function isPost(value: unknown): value is Post {
  return typeof value === "object" && value !== null &&
    "id" in value && typeof value.id === "number" &&
    "title" in value && typeof value.title === "string";
}

async function getPost(id: number): Promise<Post> {
  const response = await fetch(
    `https://jsonplaceholder.typicode.com/posts/${id}`
  );

  if (!response.ok) {
    throw new Error(`HTTP error: ${response.status}`);
  }

  const data: unknown = await response.json();
  if (!isPost(data)) {
    throw new Error("Unexpected response format");
  }

  return data;
}

getPost(1)
  .then(post => console.log(post.title))
  .catch(error => console.error(error));
```

Run this example in a modern browser or a Node.js version with built-in fetch and an internet connection. Notice how TypeScript helps describe the expected response but the type guard verifies it.

### DOM elements and missing values
When you select an element from a web page, the result can be `null`. Here, the result is checked to confirm that it is an input before reading its value.
```typescript
const field = document.querySelector("#movie-title");

if (field instanceof HTMLInputElement) {
  console.log(field.value);
}
```

You may also see an expression such as `document.querySelector("#movie-title") as HTMLInputElement`. This is a type assertion. It tells TypeScript which type to use. It does not convert the element or check it at runtime. The `instanceof` check handles both a missing element and an element of the wrong kind.

### DOM events and form input

TypeScript can help prevent errors when selecting HTML elements and reading user input. The following HTML and TypeScript files form a small interactive example.

**index.html**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>TypeScript example</title>
</head>
<body>
  <input id="movie-title" type="text">
  <button id="search">Search</button>
  <p id="result"></p>
  <script src="app.js" defer></script>
</body>
</html>
```

**app.ts**

```typescript
const input = document.querySelector("#movie-title");
const button = document.querySelector("#search");
const result = document.querySelector("#result");

if (
  input instanceof HTMLInputElement &&
  button instanceof HTMLButtonElement &&
  result instanceof HTMLElement
) {
  button.addEventListener("click", () => {
    const title = input.value.trim();
    result.textContent = title
      ? `Searching for: ${title}`
      : "Please enter a movie title.";
  });
}
```

Compile with `npx tsc --strict --target es2020 --noEmitOnError app.ts` and open **index.html** in a browser.

### Putting it together with a library
This example uses an interface for the book data, a private array, and a child class that can call a protected method. An ISBN is stored as text because it is used as an identifier.
```typescript
interface Book {
  title: string;
  author: string;
  isbn: string;
  publishedYear: number;
  genre?: string;
}

class Library {
  private books: Book[] = [];

  addBook(book: Book): void {
    this.books.push(book);
  }

  getBookDetails(isbn: string): Book | undefined {
    return this.books.find(book => book.isbn === isbn);
  }

  protected getBookTitles(): string[] {
    return this.books.map(book => book.title);
  }
}

class DigitalLibrary extends Library {
  constructor(public readonly website: string) {
    super();
  }

  listBooks(): string[] {
    return this.getBookTitles();
  }
}

const myLibrary = new DigitalLibrary("https://www.mylibrary.com");

myLibrary.addBook({
  title: "1984",
  author: "George Orwell",
  isbn: "9780451524935",
  publishedYear: 1949,
  genre: "dystopian fiction",
});

myLibrary.addBook({
  title: "The Hobbit",
  author: "J.R.R. Tolkien",
  isbn: "9780547928227",
  publishedYear: 1937,
});

const book = myLibrary.getBookDetails("9780451524935");
console.log(book?.title ?? "Book unavailable"); // 1984
console.log(myLibrary.listBooks());             // ["1984", "The Hobbit"]
console.log(myLibrary.website);
```
The return type of `getBookDetails()` includes `undefined` because `find()` may come up empty. The example uses `?.` and `??` to handle that case.

### Configuring a TypeScript project

The **tsconfig.json** file controls how TypeScript checks and compiles a project. For example, the following configuration is suitable for a small CommonJS Node.js project with source files in a **src** folder.

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "CommonJS",
    "strict": true,
    "noEmitOnError": true,
    "rootDir": "src",
    "outDir": "dist"
  },
  "include": ["src/**/*.ts"]
}
```

| Setting | Description |
| --- | --- |
| `target` | Determines the JavaScript version produced by the compiler. |
| `module` | Determines how module code is emitted. |
| `strict` | Enables a group of stronger type-checking rules. |
| `noEmitOnError` | Prevents JavaScript generation when there are compiler errors. |
| `rootDir` | Identifies the source directory structure. |
| `outDir` | Specifies where generated JavaScript is written. |
| `include` | Identifies which source files belong to the project. |

Run `npx tsc` from the project folder to compile, `npx tsc --noEmit` to check types without generating files, or `npx tsc --watch` to recompile when files change.

### Common mistakes to avoid

| Mistake | Better approach |
| --- | --- |
| Using any everywhere | Use inference, specific types, or unknown with runtime checks. |
| Assuming an interface validates JSON | Validate incoming data using type guards or a validation library. |
| Ignoring null or undefined | Use narrowing, optional chaining, and appropriate fallbacks. |
| Using assertions to silence errors | Understand the error and verify the actual value first. |
| Running browser DOM code in Node.js | Run DOM examples in the browser with the required HTML. |
| Running old generated JavaScript | Recompile after changing the .ts file. |

### JavaScript vs. TypeScript — Main Differences
TypeScript is a programming language built on JavaScript that adds optional static typing and additional tools for detecting errors before execution. Unlike Python and JavaScript, which are separate programming languages, TypeScript is a superset of JavaScript. Most standard JavaScript code is also valid TypeScript syntax, although the TypeScript compiler may report type errors.

The main advantage of TypeScript is improved code reliability, maintainability, and development-time error detection, particularly when working on larger applications.


| Concept | JavaScript | TypeScript |
| --- | --- | --- |
| Language type | Dynamically typed | Statically typed, with optional type annotations |
| File extension | `.js` | `.ts` |
| File extension with JSX | `.jsx` | `.tsx` |
| Execution | Runs in browsers and JavaScript runtimes | Normally converted into JavaScript before execution |
| Type checking | Primarily at runtime | During development and compilation |
| Variable declaration | `let x = 5` | `let x: number = 5` |
| Constant declaration | `const PI = 3.14` | `const PI: number = 3.14` |
| String variable | `let name = "John"` | `let name: string = "John"` |
| Boolean variable | `let active = true` | `let active: boolean = true` |
| Type inference | No static type system | Automatically infers types from values |
| Changing variable type | `let x = 5; x = "Hi";` is valid | Normally produces a type error |
| Array declaration | `let nums = [1, 2, 3]` | `let nums: number[] = [1, 2, 3]` |
| Mixed-type array | `let arr = [1, "Hi"]` | `let arr: (number \| string)[] = [1, "Hi"]` |
| Tuple | Not natively supported as a distinct type | `let person: [string, number] = ["John", 30]` |
| Object declaration | `const user = {name: "John"}` | `const user: {name: string} = {name: "John"}` |
| Function parameters | `function add(a, b) {}` | `function add(a: number, b: number) {}` |
| Function return type | Determined at runtime | `function getAge(): number { return 30; }` |
| Arrow functions | `(a, b) => a + b` | `(a: number, b: number): number => a + b` |
| Optional parameter | `function greet(name) {}` | `function greet(name?: string) {}` |
| Default parameter | `function greet(name = "Guest") {}` | `function greet(name: string = "Guest") {}` |
| Rest parameters | `function sum(...nums) {}` | `function sum(...nums: number[]) {}` |
| Function overloading | Implemented manually | Supports overload signatures with a single implementation |
| Interfaces | Not supported | `interface Person { name: string; }` |
| Type aliases | Not supported | `type ID = string \| number;` |
| Union types | No static equivalent | `let id: string \| number;` |
| Intersection types | No static equivalent | `type Employee = Person & Worker;` |
| Literal types | No static equivalent | `type Status = "Pass" \| "Fail";` |
| Generics | No static equivalent | `function identity<T>(x: T): T { return x; }` |
| Generic constraints | Not supported | `T extends Person` |
| Enums | Usually implemented using objects | `enum Status { Pass, Fail }` |
| Optional object property | A property can be absent | `age?: number` |
| Read-only property | Can use Object.freeze() or property descriptors | `readonly id: number` |
| Type assertion | Not supported | `value as string` |
| Const assertion | Not supported | `as const` |
| Type narrowing | Runtime checks using typeof and instanceof | Runtime checks also refine the static type |
| Custom type guards | Boolean-returning validation functions | Type predicates such as `value is Person` |
| Utility types | Not supported | `Partial<T>`, `Pick<T>`, `Omit<T>`, `Record<K, V>` |
| keyof operator | Not supported | Produces a union of property names |
| Indexed access types | Not supported | `Person["name"]` retrieves a property's type |
| any type | Values are dynamically typed | `any` explicitly bypasses most type checking |
| unknown type | Not supported as a static type | `unknown` requires type checking before most operations |
| never type | Not supported | Represents a value that cannot occur |
| void return type | Cannot explicitly declare | Indicates that a function provides no useful return value |
| Null and undefined | Both supported | Both supported, with optional strict null checking |
| Optional chaining | `user?.name` | `user?.name`, with additional type checking |
| Nullish coalescing | `name ?? "Guest"` | `name ?? "Guest"`, with additional type checking |
| Class declaration | `class Person {}` | `class Person {}` with optional property and method types |
| Constructor | `constructor(name) {}` | `constructor(name: string) {}` |
| Access modifiers | Native private fields using `#` | `public`, `private`, `protected`, and native `#` fields |
| Constructor parameter properties | Not supported | `constructor(public name: string) {}` |
| Abstract classes | No native abstract class syntax | `abstract class Animal {}` |
| Abstract methods | Must be implemented manually | `abstract speak(): void;` |
| Class inheritance | `class Dog extends Animal {}` | `class Dog extends Animal {}` |
| Interface implementation | Not supported | `class Car implements Vehicle {}` |
| Method overriding | Supported | Supported, with an optional `override` keyword |
| Static members | Supported | Supported, with optional type annotations |
| Module imports | `import { add } from "./math";` | Same syntax, with additional type checking |
| Type-only imports | Not supported | `import type { Person } from "./types";` |
| DOM manipulation | `document.querySelector("#input")` | Same DOM API, with element and null type checking |
| Asynchronous functions | `async function getData() {}` | `async function getData(): Promise<Data> {}` |
| Promise types | Cannot explicitly declare the resolved type | `Promise<string>` |
| Runtime validation | Must be performed explicitly | Must still be performed explicitly |
| Error detection | Runtime errors, linters and analysis tools | Compiler type errors, runtime errors and linters |
| Compiler | Not required for ordinary execution | TypeScript compiler (`tsc`) or another transformation tool |
| Installation | No separate language installation for browser use | `npm install --save-dev typescript` |
| Project configuration | `package.json`, optionally `jsconfig.json` | `package.json` and `tsconfig.json` |
| Type declaration files | Not part of standard JavaScript | `.d.ts` files describe types |
| Third-party library types | Runtime APIs, optionally documented with JSDoc | Built-in declarations or packages such as `@types/node` |
| React support | JSX components | TSX components with typed props and state |
| IDE support | Autocompletion and code analysis | Enhanced type-aware autocompletion and error detection |
| Runtime performance | Executes as JavaScript | Generated JavaScript generally has comparable performance |
| Learning curve | Lower initial learning curve | Requires additional knowledge of the type system |
| Typical use | Small scripts, interactive websites and applications | Maintainable applications, shared libraries and larger codebases |

#### Important Behavioral Differences
Unlike Python and JavaScript, JavaScript and TypeScript share the same underlying runtime behavior. Features such as array methods, loops, DOM manipulation, asynchronous programming, truthy and falsy values, and equality operators generally behave identically.

The important differences concern how code is checked before execution.

| Concept | JavaScript | TypeScript |
| --- | --- | --- |
| Incorrect function argument | May execute and produce an unexpected result or runtime error. | Can report incompatible arguments before execution. |
| Missing object property | Usually returns `undefined`. | Can report that the property does not exist on the declared type. |
| Variable type changes | Allowed at runtime. | Normally rejected when incompatible with the variable's declared or inferred type. |
| Incorrect array element type | Can be inserted into an array. | Can produce a type error when the array has a declared or inferred element type. |
| Null and undefined | Problems are often discovered during execution. | Strict null checking helps detect potentially missing values before execution. |
| Refactoring | Changes may introduce errors discovered later. | Type checking can identify affected parts of the application. |
| Interfaces and type aliases | Not available. | Used during type checking and removed from generated JavaScript. |
| Read-only properties | Require JavaScript runtime mechanisms for enforcement. | The `readonly` modifier provides compile-time protection. |
| Private class members | Native `#` fields provide runtime privacy. | The `private` modifier provides type-checking restrictions; `#` also provides runtime privacy. |
| API response validation | Must validate incoming data at runtime. | Type annotations alone do not validate incoming data at runtime. |
| Compilation errors | No mandatory separate compilation step. | Type errors can be detected during compilation; use `noEmitOnError` to prevent output when errors occur. |

#### Practical Code Comparison
**JavaScript**
```js
function add(a, b) {
    return a + b;
}

console.log(add(5, 10));   // 15
console.log(add(5, "10")); // "510"
```

**TypeScript**
```ts
function add(a: number, b: number): number {
    return a + b;
}

console.log(add(5, 10));   // 15
console.log(add(5, "10")); // TypeScript type error
```

TypeScript detects that "10" is a string rather than a number before the application runs.

## React

**React** is an open-source JavaScript library originally developed at Facebook (now Meta) for creating interactive user interfaces. It allows developers to divide a web application into small, reusable pieces called components, each of which can have its own appearance and behavior. Instead of manually finding HTML elements and changing the DOM every time data changes, developers describe what the interface should look like, and React updates the necessary parts of the DOM. React works with HTML, CSS, JavaScript, and TypeScript; it is not a replacement for any of these languages.

React primarily handles the user interface. For a full-stack application, it can communicate with a backend built using Node.js, Python/FastAPI, or another server technology through an API. React itself does not provide a database, backend server, or complete routing system.

### JavaScript versus React

In a traditional JavaScript application, you might select a button and a paragraph and manually change the paragraph when the button is clicked.

```html
<button id="increase">Increase</button>
<p id="count">Count: 0</p>

<script>
  let count = 0;
  document.querySelector("#increase").addEventListener("click", () => {
    count++;
    document.querySelector("#count").textContent = "Count: " + count;
  });
</script>
```

In React, you describe the same interface using a component and a state variable.

```jsx
import { useState } from "react";

export default function App() {
  const [count, setCount] = useState(0);

  return (
    <>
      <button onClick={() => setCount(c => c + 1)}>Increase</button>
      <p>Count: {count}</p>
    </>
  );
}
```

When the button is clicked, the state changes. React renders the component again and updates the displayed count. You do not need to call querySelector or change textContent yourself.

### Getting started

Make sure **Node.js** and npm are installed. Vite is a development and build tool that can set up a small React project. Use a current supported Node.js version that satisfies Vite's requirements.

```bash
node --version
npm --version
npm create vite@latest my-react-app -- --template react
cd my-react-app
npm install
npm run dev
```

Open the local URL printed in the terminal. Changes to the source files are usually reflected in the development page automatically.

For a TypeScript project, use the react-ts template instead:

```bash
npm create vite@latest my-react-ts-app -- --template react-ts
cd my-react-ts-app
npm install
npm run dev
```

The examples below are separate examples. Unless otherwise indicated, replace the contents of src/App.jsx with one example at a time. TypeScript examples use src/App.tsx in the TypeScript project.

### React project structure

A typical small Vite React project contains the following files:

```text
my-react-app/
├── public/
├── src/
│   ├── assets/
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
├── index.html
├── package.json
└── vite.config.js
```

| File or folder | Purpose |
| --- | --- |
| src/App.jsx | The main application component |
| src/main.jsx | Application entry point that connects React to the DOM |
| src/App.css | CSS styles imported by the application |
| src/index.css | Global stylesheet |
| src/assets/ | Images and other imported resources |
| public/ | Static assets served directly |
| index.html | The HTML page containing the root DOM element |
| package.json | Dependencies and npm scripts |
| vite.config.js | Vite configuration |

In a React TypeScript project, files containing JSX normally have the .tsx extension. Ordinary TypeScript modules can still use .ts.

### JSX (JavaScript XML)

**JSX** is a syntax extension used to describe an interface inside JavaScript. It resembles HTML, but is transformed into JavaScript by the build tool before execution. Curly braces allow JavaScript expressions to be inserted into markup.

```jsx
export default function App() {
  const movie = "Amadeus";
  const year = 1984;

  return (
    <section className="movie">
      <h1>{movie}</h1>
      <p>Released in {year}</p>
      <p>Next year: {year + 1}</p>
    </section>
  );
}
```

| HTML | JSX |
| --- | --- |
| **class** | **className** |
| **for** (on a label) | **htmlFor** |
| **onclick** | **onClick** |
| **img** tag without a closing slash | Self-closing **img** tag |
| Text inserted through DOM operations | JavaScript expression inside braces |

Adjacent JSX elements must be grouped, for example inside a parent div or a fragment (the shorthand empty tag). JavaScript statements such as if and for cannot be placed directly where JSX expects an expression.

### Components

A component is a reusable part of an application. It can contain markup, logic, event handlers, and state. Modern React development usually uses function components. Component names begin with an uppercase letter.

```jsx
function Header() {
  return <h1>Movie Finder</h1>;
}

function Footer() {
  return <footer>My movie collection</footer>;
}

export default function App() {
  return (
    <>
      <Header />
      <main>Search for your favorite movies.</main>
      <Footer />
    </>
  );
}
```

The component tree in this example is:

```text
App
├── Header
├── main
└── Footer
```

Older React code may contain class components that extend React.Component. They still exist, but a new student should concentrate on function components and hooks first.

### Props (properties)

**Props** are values supplied to a component by its parent. They work like function arguments and should be treated as read-only. One component can be reused with different prop values.

```jsx
function MovieCard({ title, year, genre = "Unknown" }) {
  return (
    <article>
      <h2>{title}</h2>
      <p>{year} - {genre}</p>
    </article>
  );
}

export default function App() {
  return (
    <>
      <MovieCard title="Amadeus" year={1984} genre="Drama" />
      <MovieCard title="Some Like It Hot" year={1959} />
    </>
  );
}
```

The title, year and genre are passed as props. Strings can be written in quotes; numbers and other JavaScript values are placed inside braces. Destructuring the props object makes the code easier to read.

### Children and component composition

The **children prop** lets a component wrap content provided by another component. This is useful for reusable cards, panels and layouts.

```jsx
function Panel({ title, children }) {
  return (
    <section>
      <h2>{title}</h2>
      {children}
    </section>
  );
}

export default function App() {
  return (
    <Panel title="Test summary">
      <p>All five regression tests passed.</p>
    </Panel>
  );
}
```

### Event handling

React event properties use camelCase, such as `onClick`, `onChange` and `onSubmit`. Supply a function, rather than executing that function while the component renders.

```jsx
export default function App() {
  function handleClick() {
    alert("Search started!");
  }

  return <button onClick={handleClick}>Search</button>;
}
```

Calling `handleClick()` directly in the event prop would execute it during render. To pass an argument, use an arrow function, such as `onClick={() => searchMovie("Amadeus")}`.

### State and useState

**State** is data that a component remembers between renders. The `useState` hook returns the current value and a setter function. Calling the setter queues a state update rather than immediately changing the variable in the current function call.

```jsx
import { useState } from "react";

export default function App() {
  const [count, setCount] = useState(0);

  return (
    <>
      <p>Count: {count}</p>
      <button onClick={() => setCount(previous => previous + 1)}>
        Increase
      </button>
      <button onClick={() => setCount(0)}>Reset</button>
    </>
  );
}
```

Use the functional form of a setter when the next value depends on the previous value. Changing an ordinary local variable does not tell React to update the interface.

| Props | State |
| --- | --- |
| Passed by a parent | Remembered by a component |
| Read-only to the receiving component | Updated through a setter or reducer |
| Can change when a parent renders with new values | Can change through events or other logic |

### Conditional rendering

React uses normal JavaScript logic to decide which elements should appear. You can use an if statement before the JSX, the ternary operator, or a logical AND expression.

```jsx
import { useState } from "react";

export default function App() {
  const [loggedIn, setLoggedIn] = useState(false);

  return (
    <>
      <p>{loggedIn ? "Welcome back!" : "Please log in."}</p>
      {loggedIn && <p>Your profile is available.</p>}
      <button onClick={() => setLoggedIn(value => !value)}>
        {loggedIn ? "Log out" : "Log in"}
      </button>
    </>
  );
}
```

This only demonstrates a UI state change; it is not a real authentication mechanism.

### Lists and keys

The JavaScript `map` method is often used to turn data into a list of components. Each item needs a stable key that is unique among its siblings. Keys help React associate an item with its existing component when the list changes.

```jsx
export default function App() {
  const movies = [
    { id: 1, title: "Amadeus" },
    { id: 2, title: "Some Like It Hot" },
    { id: 3, title: "Raiders of the Lost Ark" }
  ];

  return (
    <ul>
      {movies.map(movie => (
        <li key={movie.id}>{movie.title}</li>
      ))}
    </ul>
  );
}
```

Avoid random keys or array indexes when a list can be reordered, filtered, or edited. A stable identifier from the data is preferable.

### Updating objects and arrays in state

Treat objects and arrays held in state as immutable. Create a new object or array instead of modifying the old one with push, splice, or direct property assignment.

```jsx
import { useState } from "react";

export default function App() {
  const [tests, setTests] = useState([
    { id: 1, name: "Upload file", status: "Not Run" },
    { id: 2, name: "Search document", status: "Not Run" }
  ]);

  function markPassed(id) {
    setTests(previous => previous.map(test =>
      test.id === id ? { ...test, status: "Pass" } : test
    ));
  }

  function removeTest(id) {
    setTests(previous => previous.filter(test => test.id !== id));
  }

  return (
    <ul>
      {tests.map(test => (
        <li key={test.id}>
          {test.name}: {test.status}
          <button onClick={() => markPassed(test.id)}>Pass</button>
          <button onClick={() => removeTest(test.id)}>Remove</button>
        </li>
      ))}
    </ul>
  );
}
```

| Operation | Typical approach |
| --- | --- |
| Add an item | Spread syntax: [...previous, newItem] |
| Remove an item | filter() |
| Update an item | map() and object spread |
| Sort items | Copy the array before calling sort(), or use toSorted() |

Spread syntax creates a shallow copy. If you update nested objects, copy each relevant level.

### Forms and controlled inputs

A controlled input receives its value from React state and updates that state when the user types. A normal submit event can be handled without refreshing the page by calling `preventDefault()`.

```jsx
import { useState } from "react";

export default function App() {
  const [title, setTitle] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(event) {
    event.preventDefault();

    if (!title.trim()) {
      setMessage("Please enter a movie title.");
      return;
    }

    setMessage("Searching for: " + title.trim());
  }

  return (
    <form onSubmit={handleSubmit}>
      <label htmlFor="title">Movie title:</label>
      <input
        id="title"
        value={title}
        onChange={event => setTitle(event.target.value)}
      />
      <button type="submit">Search</button>
      <p role="status">{message}</p>
    </form>
  );
}
```

Because this is a form, pressing Enter in the input can also submit it. For real applications, validate incoming data on the backend as well.

### Sharing state between components

When several components need to use the same state, place it in their closest shared parent. The parent passes data and callback functions to the children as props. This is known as **lifting state up**.

```jsx
import { useState } from "react";

function SearchBox({ query, onQueryChange }) {
  return (
    <input
      aria-label="Search movies"
      value={query}
      onChange={event => onQueryChange(event.target.value)}
    />
  );
}

function SearchResults({ query }) {
  const movies = ["Amadeus", "The Hobbit", "Some Like It Hot"];
  const matches = movies.filter(movie =>
    movie.toLowerCase().includes(query.toLowerCase())
  );

  return (
    <ul>
      {matches.map(movie => <li key={movie}>{movie}</li>)}
    </ul>
  );
}

export default function App() {
  const [query, setQuery] = useState("");

  return (
    <>
      <SearchBox query={query} onQueryChange={setQuery} />
      <SearchResults query={query} />
    </>
  );
}
```

The results are calculated from query during rendering. They do not require a separate state variable or an effect.

### Rendering and the virtual DOM

React rendering calculates which interface should be displayed from the current props and state. During reconciliation, React identifies how the newly produced tree relates to the previous one, and during the commit it makes the necessary changes to the actual DOM.

```text
User interaction
      |
      v
State update
      |
      v
Render: calculate next UI
      |
      v
Commit: update actual DOM where necessary
      |
      v
Updated interface
```

Rendering a component does not necessarily mean every element will be replaced. Keep rendering pure: do not modify external variables, start requests, or create subscriptions directly in the component's render logic.

### Hooks

**Hooks** are React functions that allow function components to use React features such as state, context, references and effects.

| Hook | Purpose |
| --- | --- |
| `useState` | Store and update local state |
| `useEffect` | Synchronize a component with an external system |
| `useRef` | Keep a mutable reference or access a DOM element |
| `useContext` | Read a shared context value |
| `useReducer` | Manage state through actions and a reducer function |
| `useMemo` | Cache a calculated value when useful for performance |
| `useCallback` | Cache a function reference when useful for performance |

Call ordinary hooks at the top level of a function component or custom hook, rather than inside loops, conditions or event handlers. React relies on a consistent hook call order. The special React use API has different rules and is outside the scope of this introduction.

### useEffect and cleanup

An effect is useful when a component needs to interact with something outside React, such as a browser timer, network connection or external library. Effects run after a commit. They can return a function to clean up resources.

```jsx
import { useEffect, useState } from "react";

export default function App() {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => {
      setSeconds(previous => previous + 1);
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  return <p>Elapsed seconds: {seconds}</p>;
}
```

| Dependency argument | Effect behavior |
| --- | --- |
| No dependency array | Runs after every component commit |
| [] | Runs on mount, with cleanup on unmount |
| [query] | Runs on mount and when query changes |

Cleanup also runs before the effect synchronizes again after dependency changes. In development, Strict Mode may perform an additional setup and cleanup cycle to expose bugs. Include every reactive dependency used by the effect; do not suppress warnings just to force the desired timing.

Use an event handler for actions caused by a specific click or submit. Do not use an effect simply to calculate values that can be derived from existing props or state.

### useRef

A `ref` can hold a value that survives rendering without causing a render when it changes. It is also useful for focusing an input, scrolling, or interacting with a DOM element.

```jsx
import { useRef } from "react";

export default function App() {
  const inputRef = useRef(null);

  return (
    <>
      <input ref={inputRef} aria-label="Movie title" />
      <button onClick={() => inputRef.current?.focus()}>
        Focus search field
      </button>
    </>
  );
}
```

Use state when a change needs to appear on the screen, and a ref when React does not need to re-render in response to that change.

### Context and useContext

**Context** allows components within a provider to read shared information without passing the same prop through every intermediate component. Examples include a theme or language selection.

```jsx
import { createContext, useContext, useState } from "react";

const ThemeContext = createContext("light");

function Toolbar() {
  const theme = useContext(ThemeContext);
  return <p>Current theme: {theme}</p>;
}

export default function App() {
  const [theme, setTheme] = useState("light");

  return (
    <ThemeContext.Provider value={theme}>
      <Toolbar />
      <button onClick={() =>
        setTheme(previous => previous === "light" ? "dark" : "light")
      }>
        Toggle theme
      </button>
    </ThemeContext.Provider>
  );
}
```

Context distributes values; it is not a replacement for all local state. For unrelated components with extensive shared state, a state management library may be useful later.

### useReducer

A **reducer** is a function that receives the current state and an action and returns the next state. `useReducer` can make state changes easier to follow when several related actions are involved.

```jsx
import { useReducer } from "react";

function reducer(state, action) {
  switch (action.type) {
    case "pass":
      return { ...state, passed: state.passed + 1 };
    case "fail":
      return { ...state, failed: state.failed + 1 };
    case "reset":
      return { passed: 0, failed: 0 };
    default:
      throw new Error("Unknown action");
  }
}

export default function App() {
  const [state, dispatch] = useReducer(reducer, { passed: 0, failed: 0 });

  return (
    <>
      <p>Passed: {state.passed}; Failed: {state.failed}</p>
      <button onClick={() => dispatch({ type: "pass" })}>Pass</button>
      <button onClick={() => dispatch({ type: "fail" })}>Fail</button>
      <button onClick={() => dispatch({ type: "reset" })}>Reset</button>
    </>
  );
}
```

Reducers should be pure and should not mutate the previous state.

### Custom hooks

A custom hook is a function whose name starts with use and that can call other hooks. It lets you reuse stateful behavior across components while each call maintains its own state.

```jsx
import { useState } from "react";

function useToggle(initialValue = false) {
  const [value, setValue] = useState(initialValue);
  const toggle = () => setValue(previous => !previous);
  return [value, toggle];
}

export default function App() {
  const [visible, toggleVisible] = useToggle();

  return (
    <>
      <button onClick={toggleVisible}>Show / hide details</button>
      {visible && <p>Additional information about the movie.</p>}
    </>
  );
}
```

### Styling React applications

Ordinary CSS still works in React. Import a CSS stylesheet and refer to a class using className.

**App.css**

```css
.movie-card {
  border: 1px solid #cccccc;
  border-radius: 8px;
  padding: 16px;
  margin: 10px;
}
```

**App.jsx**

```jsx
import "./App.css";

export default function App() {
  return (
    <article className="movie-card">
      <h2>Amadeus</h2>
      <p>1984</p>
    </article>
  );
}
```

Inline styles use a JavaScript object, for example `style={{ backgroundColor: "white" }}`. CSS Modules, Tailwind CSS and component libraries are additional styling options, not requirements for React.

### Modules and imports

As applications grow, keep reusable components in their own files.

**src/components/MovieCard.jsx**

```jsx
export default function MovieCard({ title }) {
  return <h2>{title}</h2>;
}
```

**src/App.jsx**

```jsx
import MovieCard from "./components/MovieCard";

export default function App() {
  return <MovieCard title="Amadeus" />;
}
```

Vite resolves this relative component import. Named exports are also supported; their import syntax uses braces.

### API calls with fetch and async/await

React uses JavaScript's fetch API just like a traditional JavaScript application. It is important to handle loading, successful responses, empty results and errors. For a request made when a component appears, an effect can start the request and cancel it when no longer needed.

```jsx
import { useEffect, useState } from "react";

export default function App() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();

    async function loadPosts() {
      try {
        const response = await fetch(
          "https://jsonplaceholder.typicode.com/posts",
          { signal: controller.signal }
        );

        if (!response.ok) {
          throw new Error("HTTP error: " + response.status);
        }

        const data = await response.json();
        if (!Array.isArray(data)) {
          throw new Error("Unexpected response");
        }

        if (!controller.signal.aborted) {
          setPosts(data);
        }
      } catch (err) {
        if (!controller.signal.aborted) {
          setError(err.message);
        }
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }

    loadPosts();
    return () => controller.abort();
  }, []);

  if (loading) return <p role="status">Loading...</p>;
  if (error) return <p role="alert">{error}</p>;
  if (posts.length === 0) return <p>No posts found.</p>;

  return (
    <ul>
      {posts.slice(0, 5).map(post => (
        <li key={post.id}>{post.title}</li>
      ))}
    </ul>
  );
}
```

This example requires an internet connection and the API to be available. It assumes the demo API returns posts with id and title properties; production code should also validate each item. A request triggered by a form submission can be made directly in the submit handler. Larger applications often use framework data loading or a library such as TanStack Query to manage caching, retries and request lifecycles.

### React and a full-stack application

React can act as the presentation layer in a full-stack architecture.

```text
User
  |
React front end (browser)
  | HTTP request / JSON response
Backend API (FastAPI or Express)
  |
Application logic
  |
PostgreSQL / external API
```

For example, a React interface for your RAG handbook project could send an uploaded document and question to a Python backend. The Python backend would continue handling parsing, chunking, embeddings, FAISS retrieval and response generation. React would display upload status, the user's question, the answer and any error messages.

For different front-end and backend origins, configure CORS on the server or use an appropriate development proxy. Keep API secrets and database credentials on the server; front-end variables and bundled code are visible to users.

### Routing and single-page applications

A **single-page application** (SPA) can change its visible screen as the URL changes without requiring a new full HTML page from the server for every navigation. React itself does not include a full routing library.

React Router is one popular option. Install it in your Vite project:

```bash
npm install react-router
```

**App.jsx**

```jsx
import {
  BrowserRouter, Routes, Route, Link
} from "react-router";

function Home() {
  return <h1>Home page</h1>;
}

function About() {
  return <h1>About this application</h1>;
}

export default function App() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link>{" | "}
        <Link to="/about">About</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="*" element={<h1>Page not found</h1>} />
      </Routes>
    </BrowserRouter>
  );
}
```

When deploying a browser-history SPA, configure the host to serve index.html for application routes. A client-side route is not a security boundary; protected backend endpoints still require authorization.

### Using React with TypeScript

TypeScript is particularly useful for defining component props, state and expected API data. Use the `react-ts` Vite template and the .tsx extension for components containing JSX.

```tsx
import { useState } from "react";
import type { ChangeEvent } from "react";

interface Movie {
  id: number;
  title: string;
  year: number;
}

interface MovieCardProps {
  movie: Movie;
}

function MovieCard({ movie }: MovieCardProps) {
  return <p>{movie.title} ({movie.year})</p>;
}

export default function App() {
  const [movies] = useState<Movie[]>([
    { id: 1, title: "Amadeus", year: 1984 },
    { id: 2, title: "Some Like It Hot", year: 1959 }
  ]);
  const [query, setQuery] = useState("");

  function handleChange(event: ChangeEvent<HTMLInputElement>) {
    setQuery(event.currentTarget.value);
  }

  return (
    <>
      <input
        aria-label="Search movies"
        value={query}
        onChange={handleChange}
      />

      {movies
        .filter(movie =>
          movie.title.toLowerCase().includes(query.toLowerCase())
        )
        .map(movie => <MovieCard key={movie.id} movie={movie} />)}
    </>
  );
}
```

TypeScript can often infer a state type from its initial value. Specify a generic type when inference is insufficient, such as `useState<Movie[]>([])` for an initially empty movie list. Type annotations do not validate API data at runtime.

### Performance and memoization

React provides useMemo, useCallback and memo to avoid certain repeated calculations, changing function references or component renders. They are optimization tools, not something you need for every component. Measure the performance problem before applying them.

```jsx
import { useMemo, useState } from "react";

const movies = ["Amadeus", "The Hobbit", "Some Like It Hot"];

export default function App() {
  const [query, setQuery] = useState("");

  const matches = useMemo(() =>
    movies.filter(movie =>
      movie.toLowerCase().includes(query.toLowerCase())
    ), [query]);

  return (
    <>
      <input
        aria-label="Filter movies"
        value={query}
        onChange={event => setQuery(event.target.value)}
      />
      <p>{matches.join(", ")}</p>
    </>
  );
}
```

For three movies this optimization is unnecessary. It illustrates the syntax, which may be useful for genuinely expensive calculations on larger datasets.

### Testing React applications

For QA engineers, React applications are tested at several levels.

| Type of test | What is tested | Common tools |
| --- | --- | --- |
| **Unit test** | Pure functions and isolated logic | Vitest, Jest |
| **Component test** | Behavior of an individual component | React Testing Library |
| **Integration test** | Interaction between components or with an API | Testing Library, MSW |
| **End-to-end test** | Complete user journeys in a browser | Playwright, Cypress, Selenium |
| **Accessibility test** | Keyboard access, labels, roles and other accessibility requirements | axe-core and manual checks |

For example, the following component test uses Vitest and Testing Library. Install the dependencies:

```bash
npm install -D vitest jsdom @testing-library/react @testing-library/user-event
```

**src/Counter.jsx**

```jsx
import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);
  return (
    <>
      <p>Count: {count}</p>
      <button onClick={() => setCount(c => c + 1)}>Increase</button>
    </>
  );
}
```

**src/Counter.test.jsx**

```jsx
import { afterEach, expect, test } from "vitest";
import { render, screen, cleanup } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import Counter from "./Counter";

afterEach(cleanup);

test("increases the count after a button click", async () => {
  const user = userEvent.setup();
  render(<Counter />);
  await user.click(screen.getByRole("button", { name: "Increase" }));
  expect(screen.getByText("Count: 1")).toBeTruthy();
});
```

Run the test using the Vite React project configuration:

```bash
npx vitest run --environment jsdom
```

Test behavior from the user's perspective: interact with the rendered interface and check the observable result instead of relying on internal state or implementation details.

### Putting it together: a QA test tracker

This example combines components, props, state, form submission, array methods, controlled inputs, conditional rendering and derived data. It can run in src/App.jsx without additional libraries.

```jsx
import { useState } from "react";

const initialTests = [
  { id: 1, name: "Upload document", status: "Not Run" },
  { id: 2, name: "Ask a question", status: "Not Run" }
];

function TestRow({ test, onStatusChange, onRemove }) {
  return (
    <tr>
      <td>{test.name}</td>
      <td>
        <select
          aria-label={"Status for " + test.name}
          value={test.status}
          onChange={event => onStatusChange(test.id, event.target.value)}
        >
          {["Not Run", "Pass", "Fail", "Blocked"].map(status => (
            <option key={status} value={status}>{status}</option>
          ))}
        </select>
      </td>
      <td>
        <button onClick={() => onRemove(test.id)}>Remove</button>
      </td>
    </tr>
  );
}

export default function App() {
  const [tests, setTests] = useState(initialTests);
  const [name, setName] = useState("");
  const [error, setError] = useState("");

  const passed = tests.filter(test => test.status === "Pass").length;
  const failed = tests.filter(test => test.status === "Fail").length;

  function addTest(event) {
    event.preventDefault();

    if (!name.trim()) {
      setError("Enter a test name.");
      return;
    }

    const newTest = {
      id: crypto.randomUUID(),
      name: name.trim(),
      status: "Not Run"
    };

    setTests(previous => [...previous, newTest]);
    setName("");
    setError("");
  }

  function updateStatus(id, status) {
    setTests(previous => previous.map(test =>
      test.id === id ? { ...test, status } : test
    ));
  }

  function removeTest(id) {
    setTests(previous => previous.filter(test => test.id !== id));
  }

  return (
    <main>
      <h1>QA Test Tracker</h1>

      <form onSubmit={addTest}>
        <label htmlFor="test-name">Test name:</label>
        <input
          id="test-name"
          value={name}
          onChange={event => setName(event.target.value)}
        />
        <button type="submit">Add test</button>
        {error && <p role="alert">{error}</p>}
      </form>

      <p>Total: {tests.length} | Passed: {passed} | Failed: {failed}</p>

      {tests.length === 0 ? (
        <p>No tests available.</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th scope="col">Test</th>
              <th scope="col">Status</th>
              <th scope="col">Action</th>
            </tr>
          </thead>
          <tbody>
            {tests.map(test => (
              <TestRow
                key={test.id}
                test={test}
                onStatusChange={updateStatus}
                onRemove={removeTest}
              />
            ))}
          </tbody>
        </table>
      )}
    </main>
  );
}
```

Run this on the local development server, which supports `crypto.randomUUID()` in a secure context such as `localhost`. State is stored in memory, so a refresh resets the tracker. Future enhancements could include persistent storage, filtering by status, API integration and automated tests.

### Building the application

Vite generates optimized files for deployment with the following command.

```bash
npm run build
npm run preview
```

The build output is normally in **dist/**. The preview command helps inspect the production build locally; it is not a production hosting service. TypeScript projects generated by Vite normally include type checking in their build script; check package.json for the actual command.

### Common React libraries and tools

| Tool | Purpose |
| --- | --- |
| **Vite** | Development server and production build |
| **React Router** | Routing and navigation |
| **TanStack Query** | Server data caching and request management |
| **Redux Toolkit / Zustand** | Shared application state |
| **React Hook Form** | Form management |
| **Zod** | Runtime validation |
| **Material UI** | Prebuilt UI components |
| **Vitest / React Testing Library** | Unit and component testing |
| **Playwright / Cypress** | Browser automation and end-to-end testing |
| **Next.js** | React-based framework with routing and server rendering capabilities |

React is the core UI library; the tools listed here are optional additions. Start with React itself before adding extra dependencies.

### Common beginner mistakes

| Mistake | Better approach |
| --- | --- |
| Changing DOM elements manually | Update state and describe the UI in JSX |
| Calling an event handler during rendering | Pass a function as the event handler |
| Mutating state directly | Create a new object or array and use the setter |
| Missing or unstable list keys | Use a stable ID from the data |
| Calling ordinary hooks inside conditions | Call them at the top level |
| Using effects to calculate derived state | Calculate from props or state during rendering |
| Forgetting effect cleanup | Cancel requests, timers and subscriptions when needed |
| Keeping secrets in the frontend | Store credentials on the backend |
| Assuming TypeScript validates API data | Verify external values at runtime |
| Adding too many libraries at the start | Learn the built-in features first |

### Further reading

- [React Learn](https://react.dev/learn) — official introductory tutorials.
- [React: Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects) — effects and cleanup.
- [React: Updating Arrays in State](https://react.dev/learn/updating-arrays-in-state) — immutable updates.
- [React: Using TypeScript](https://react.dev/learn/typescript) — typed components and events.
- [Vite: Getting Started](https://vite.dev/guide/) — project setup.
- [React Router](https://reactrouter.com/) — navigation.
- [Testing Library](https://testing-library.com/docs/react-testing-library/intro/) — component testing.
## PostgreSQL

**PostgreSQL** is an open-source relational database management system (RDBMS) that stores structured information in tables consisting of rows and columns. It uses SQL (Structured Query Language) to create databases, retrieve information, modify records, and define relationships between tables. PostgreSQL runs as a database server and can be accessed through command-line tools, graphical applications such as pgAdmin, or programming languages such as Python and JavaScript.

In a full-stack application, the frontend typically communicates with a backend API, which uses PostgreSQL to store, retrieve, and update persistent data. PostgreSQL also supports advanced functionality such as transactions, views, indexes, stored functions, JSON data, and extensions.

### Basic database terminology

| Term | Description |
| --- | --- |
| Database | A collection of related schemas and data |
| Schema | A namespace that groups tables and other database objects |
| Table | A collection of records organized into columns |
| Row / record | An individual entry in a table |
| Column / field | A particular attribute stored for each row |
| Primary key | A unique, non-null identifier for a row |
| Foreign key | A constraint linking a column or group of columns to a key in another table |
| Constraint | A rule enforced by the database |
| Query | A request to retrieve or manipulate data |
| Index | A structure that helps PostgreSQL locate data efficiently |
| Transaction | One or more database operations treated as a single unit of work |

### Using PostgreSQL from the command line

After installing PostgreSQL, you can use the psql command-line client to connect to the database server. On Windows, include the PostgreSQL bin directory in PATH if the psql command is not recognized, or launch SQL Shell (psql).

Open Command Prompt, PowerShell, or a terminal:

```bash
psql -U postgres -d postgres
psql -h localhost -p 5432 -U postgres -d school
```

The first command connects to the postgres database using the postgres role. The second connects to the school database on the specified host and port, once it exists. The default PostgreSQL port is usually 5432.

| psql command | Purpose |
| --- | --- |
| `\l` | List databases |
| `\c school` | Connect to the school database |
| `\dt` | List visible tables |
| `\d students` | Display the structure of the students table |
| `\dn` | List schemas |
| `\du` | List database roles |
| `\conninfo` | Show current connection details |
| `\?` | Show psql meta-command help |
| `\h UPDATE` | Show SQL syntax help for UPDATE |
| `\i script.sql` | Execute a SQL script |
| `\q` | Quit psql |

Commands beginning with a backslash are specific to psql and do not normally require a semicolon. SQL statements normally end in a semicolon. If using pgAdmin's Query Tool, connect to the desired database using the graphical interface rather than using psql meta-commands.

### Creating a database and tables

Create a database in a development environment:

```sql
CREATE DATABASE school;
```

Connect to it in psql:

```text
\c school
```

The examples in this section use three related tables: students, courses, and enrollments. Run the following setup once in an empty school database. Other examples either query these tables or explicitly identify separate practice tables.

```sql
CREATE TABLE students (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    age INTEGER CHECK (age >= 0),
    grade INTEGER CHECK (grade BETWEEN 0 AND 100),
    email VARCHAR(150) UNIQUE,
    country VARCHAR(50)
);

CREATE TABLE courses (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR(100) NOT NULL UNIQUE,
    hours INTEGER NOT NULL CHECK (hours > 0),
    cost NUMERIC(10, 2) NOT NULL CHECK (cost >= 0)
);

CREATE TABLE enrollments (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id),
    course_id INTEGER NOT NULL REFERENCES courses(id),
    enrolled_on DATE NOT NULL DEFAULT CURRENT_DATE,
    UNIQUE (student_id, course_id)
);
```

### Common PostgreSQL data types

| Data type | Description | Example |
| --- | --- | --- |
| INTEGER / INT | Whole numbers | 54 |
| SMALLINT | Smaller whole-number range | 100 |
| BIGINT | Larger whole-number range | 9000000000 |
| NUMERIC(10,2) | Exact decimal number with specified precision and scale | 99.95 |
| REAL / DOUBLE PRECISION | Approximate floating-point numbers | 3.14159 |
| VARCHAR(100) | Variable-length text limited to 100 characters | 'Barry' |
| TEXT | Variable-length text without a declared length limit | 'Course description' |
| BOOLEAN | True or false | TRUE |
| DATE | Calendar date | '2026-12-15' |
| TIMESTAMP | Date and time without time zone | '2026-12-15 09:30:00' |
| TIMESTAMPTZ | A timestamp representing an instant, displayed in the session time zone | '2026-12-15 09:30:00+02' |
| JSONB | JSON data in a queryable binary representation | '{"status":"Pass"}' |
| UUID | Universally unique identifier | '550e8400-e29b-41d4-a716-446655440000' |

Use NUMERIC for prices and financial values when exact decimal arithmetic matters. An identity column generates values automatically. SERIAL is an older PostgreSQL shorthand still commonly seen in existing code; identity columns are the modern SQL-standard alternative.

### Constraints

| Constraint | Purpose |
| --- | --- |
| PRIMARY KEY | Ensures a unique, non-null row identifier |
| FOREIGN KEY | Enforces an existing referenced key, unless null is permitted |
| NOT NULL | Prevents missing values |
| UNIQUE | Prevents duplicate values; multiple NULL values are allowed by default |
| CHECK | Enforces a condition on a row |
| DEFAULT | Supplies a value if the column is omitted or DEFAULT is requested |
| GENERATED ALWAYS AS IDENTITY | Generates values for an identity column |

For example, the grade CHECK constraint prevents grades outside 0–100, but permits NULL because the column does not have a NOT NULL constraint. A CHECK condition is satisfied when its result is true or unknown (NULL).

### INSERT — Adding records

The INSERT statement adds new rows to a table. Specify the column names rather than relying on the physical order of columns.

```sql
INSERT INTO students (first_name, last_name, age, grade, email, country)
VALUES
    ('Barry', 'Hammer', 54, 95, 'barry@example.com', 'Israel'),
    ('Sarah', 'Jones', 22, 88, 'sarah@example.com', 'Israel'),
    ('John', 'Smith', 25, 76, 'john@example.com', 'USA'),
    ('David', 'Green', 30, 91, NULL, 'Netherlands')
RETURNING *;

INSERT INTO courses (title, hours, cost)
VALUES
    ('Python', 40, 300.00),
    ('JavaScript', 30, 250.00),
    ('Web Development', 60, 450.00),
    ('Git Basics', 10, 80.00);
```

RETURNING reports the inserted rows, including their automatically generated IDs. The relationship examples below assume these are the first records in the newly created tables.

### SELECT — Retrieving records

```sql
-- Retrieve every column and row.
SELECT * FROM students;

-- Retrieve specific columns.
SELECT first_name, grade FROM students;

-- Filter and sort.
SELECT first_name, grade
FROM students
WHERE grade >= 80
ORDER BY grade DESC, id ASC;

-- Limit and skip records (use a deterministic ORDER BY).
SELECT * FROM students ORDER BY id LIMIT 2 OFFSET 1;

-- Remove duplicates in the result.
SELECT DISTINCT country FROM students;
```

Column aliases make the output more readable:

```sql
SELECT first_name AS "First Name", grade AS "Final Grade"
FROM students;
```

Use single quotes for string values and double quotes for quoted identifiers such as aliases containing spaces. Unquoted SQL identifiers are folded to lowercase in PostgreSQL.

### WHERE — Filtering records

| Operator | Meaning | Example |
| --- | --- | --- |
| = | Equals | `WHERE age = 25` |
| <> or != | Not equal | `WHERE age <> 25` |
| > | Greater than | `WHERE grade > 80` |
| < | Less than | `WHERE grade < 80` |
| >= | Greater than or equal | `WHERE age >= 18` |
| <= | Less than or equal | `WHERE grade <= 90` |
| BETWEEN | Inclusive range | `WHERE grade BETWEEN 70 AND 90` |
| IN | Matches a list of values | `WHERE age IN (20, 25, 30)` |
| LIKE | Pattern matching | `WHERE first_name LIKE 'B%'` |
| ILIKE | Case-insensitive pattern matching | `WHERE first_name ILIKE 'b%'` |
| IS NULL | Missing value | `WHERE email IS NULL` |
| IS NOT NULL | Present value | `WHERE email IS NOT NULL` |
| AND | Both conditions | `WHERE age > 20 AND grade > 80` |
| OR | Either condition | `WHERE age > 20 OR grade > 80` |
| NOT | Negates a condition | `WHERE NOT (grade < 60)` |

In LIKE patterns, % matches zero or more characters and _ matches exactly one character. Use IS NULL rather than = NULL. NULL represents unknown or missing information and comparisons with it ordinarily produce unknown.

### UPDATE — Modifying existing records

```sql
UPDATE students
SET grade = 92
WHERE id = 2
RETURNING *;
```

To update several columns at once:

```sql
UPDATE students
SET age = 23, grade = 94
WHERE id = 2;
```

Without WHERE, UPDATE affects every row. Always inspect the selection first and ensure the change respects constraints. For example, adding five points without limiting the affected grades could violate the grade constraint.

```sql
BEGIN;

UPDATE students
SET grade = grade + 5
WHERE grade <= 95;

SELECT * FROM students;
ROLLBACK;
```

This example rolls back the changes rather than permanently modifying the practice data.

### DELETE, TRUNCATE and DROP

| Command | Purpose | Effect on table structure |
| --- | --- | --- |
| DELETE FROM students WHERE id = 3; | Removes selected rows | Retained |
| DELETE FROM students; | Removes all rows if constraints permit | Retained |
| TRUNCATE TABLE students; | Removes all rows, generally efficiently, subject to foreign-key rules | Retained |
| DROP TABLE students; | Removes the table and its data, subject to dependencies | Removed |

The following demonstration is reversible; run it only in the practice database:

```sql
BEGIN;
DELETE FROM students WHERE email IS NULL RETURNING *;
ROLLBACK;
```

TRUNCATE normally retains identity sequence values unless RESTART IDENTITY is specified. It has different locking, trigger, and foreign-key behavior from DELETE. Never apply DROP, TRUNCATE, or an unrestricted DELETE to production data without authorization and a verified recovery plan.

### ALTER TABLE — Modifying table structure

ALTER TABLE modifies the schema rather than individual record values.

The following examples are alternative operations, not a sequence to run against the shared school schema.

| Operation | Example |
| --- | --- |
| Add a column | `ALTER TABLE students ADD COLUMN phone VARCHAR(20);` |
| Remove a column | `ALTER TABLE students DROP COLUMN phone;` |
| Rename a column | `ALTER TABLE students RENAME COLUMN first_name TO given_name;` |
| Change a column type | `ALTER TABLE students ALTER COLUMN grade TYPE NUMERIC(5,2);` |
| Set a default | `ALTER TABLE students ALTER COLUMN grade SET DEFAULT 0;` |
| Remove a default | `ALTER TABLE students ALTER COLUMN grade DROP DEFAULT;` |
| Require a value | `ALTER TABLE students ALTER COLUMN age SET NOT NULL;` |
| Remove NOT NULL | `ALTER TABLE students ALTER COLUMN age DROP NOT NULL;` |
| Add a constraint | `ALTER TABLE students ADD CONSTRAINT adult_age CHECK (age >= 18);` |
| Rename a table | `ALTER TABLE students RENAME TO learners;` |

Existing records must satisfy newly added constraints. Some type conversions require a USING expression.

### Aggregate functions

Aggregate functions calculate summary values across several records.

```sql
SELECT COUNT(*) AS student_count,
       ROUND(AVG(age), 2) AS average_age,
       MIN(age) AS youngest,
       MAX(age) AS oldest
FROM students;

SELECT ROUND(AVG(cost), 2) AS average_cost,
       MIN(cost) AS cheapest_course,
       MAX(cost) AS most_expensive_course,
       SUM(cost) AS total_cost,
       SUM(hours) AS total_hours,
       ROUND(STDDEV(cost), 2) AS sample_standard_deviation,
       ROUND(VARIANCE(cost), 2) AS sample_variance
FROM courses;
```

| Function | Purpose |
| --- | --- |
| COUNT(*) | Counts all rows |
| COUNT(column) | Counts non-null values |
| COUNT(DISTINCT column) | Counts distinct non-null values |
| AVG() | Calculates the mean |
| SUM() | Calculates the sum |
| MIN() / MAX() | Finds minimum and maximum values |
| STDDEV() / VARIANCE() | Sample standard deviation and variance |
| ROUND() | Rounds a numeric result |

Most aggregate functions ignore NULL. The sample standard deviation and variance are NULL when fewer than two non-null values are available.

### GROUP BY and HAVING

GROUP BY groups rows that share common values. HAVING filters the aggregated groups rather than individual records.

```sql
SELECT country, COUNT(*) AS student_count,
       ROUND(AVG(grade), 2) AS average_grade
FROM students
WHERE grade IS NOT NULL
GROUP BY country
HAVING AVG(grade) >= 80
ORDER BY average_grade DESC;
```

The logical processing order is approximately FROM and JOIN, WHERE, GROUP BY, HAVING, SELECT, DISTINCT, ORDER BY, LIMIT/OFFSET. SQL is declarative; PostgreSQL may execute an equivalent optimized plan.

### Relationships between tables

| Relationship | Example | Typical implementation |
| --- | --- | --- |
| One-to-one | A student has one profile | UNIQUE foreign key |
| One-to-many | One director directs many movies | Foreign key on the many side |
| Many-to-many | Students enroll in multiple courses | Junction table with foreign keys on both sides |

The enrollments table connects students and courses, allowing each student to take several courses.

```text
students                  enrollments                 courses
---------                 -----------                 -------
id (PK)  1 ------ many   student_id (FK)
                         course_id (FK)  many ------ 1 id (PK)
                         enrolled_on
```

```sql
INSERT INTO enrollments (student_id, course_id)
VALUES (1, 1), (1, 3), (2, 2), (3, 1), (3, 3);
```

The unique constraint on student_id and course_id prevents duplicate enrollment in the same course.

### JOIN — Combining tables

```sql
SELECT s.first_name, s.last_name,
       c.title AS course, e.enrolled_on
FROM enrollments AS e
INNER JOIN students AS s ON s.id = e.student_id
INNER JOIN courses AS c ON c.id = e.course_id
ORDER BY s.id, c.id;
```

| Join type | Result |
| --- | --- |
| INNER JOIN | Rows with matching records in both tables |
| LEFT JOIN | All left-table rows and any matching right-table rows |
| RIGHT JOIN | All right-table rows and any matching left-table rows |
| FULL OUTER JOIN | Matching and unmatched rows from both tables |
| CROSS JOIN | Every possible combination of rows from both tables |

For unmatched rows in an outer join, columns from the missing side are NULL.

```sql
-- Include students with no enrollments, such as David.
SELECT s.first_name, c.title
FROM students AS s
LEFT JOIN enrollments AS e ON s.id = e.student_id
LEFT JOIN courses AS c ON c.id = e.course_id
ORDER BY s.id;

-- Find students who are not enrolled in any course.
SELECT s.first_name, s.last_name
FROM students AS s
LEFT JOIN enrollments AS e ON s.id = e.student_id
WHERE e.id IS NULL;

-- Find students enrolled in Web Development.
SELECT s.first_name, s.last_name
FROM students AS s
JOIN enrollments AS e ON s.id = e.student_id
JOIN courses AS c ON c.id = e.course_id
WHERE c.title = 'Web Development';
```

A condition on the right table placed in WHERE can eliminate unmatched rows from a LEFT JOIN. Put a right-table matching condition in ON when you want to preserve the left rows.

### Foreign-key referential actions

A foreign key can define what happens when a referenced parent record is deleted or its key is updated.

| Action | Meaning |
| --- | --- |
| NO ACTION | Rejects a change that leaves invalid references; its check may be deferred for a deferrable constraint |
| RESTRICT | Prevents the change immediately when dependent references exist |
| CASCADE | Propagates the key update or deletes dependent child rows |
| SET NULL | Sets the affected referencing columns to NULL, if allowed |
| SET DEFAULT | Sets the affected referencing columns to their defaults, which must still satisfy constraints |

The following standalone movie example demonstrates one-to-many relationships:

```sql
CREATE TABLE directors (
    director_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL
);

CREATE TABLE movies (
    movie_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    movie_title VARCHAR(100) NOT NULL,
    released_date DATE NOT NULL,
    director_id INTEGER NOT NULL
        REFERENCES directors(director_id) ON DELETE RESTRICT
);
```

To demonstrate many-to-many relationships between actors and movies:

```sql
CREATE TABLE actors (
    actor_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    birth_date DATE
);

CREATE TABLE actors_movies (
    actor_id INTEGER REFERENCES actors(actor_id) ON DELETE CASCADE,
    movie_id INTEGER REFERENCES movies(movie_id) ON DELETE CASCADE,
    actor_role VARCHAR(100) NOT NULL,
    is_lead_role BOOLEAN NOT NULL DEFAULT FALSE,
    PRIMARY KEY (actor_id, movie_id)
);
```

If a movie is deleted, its junction-table rows are deleted automatically; the actors themselves remain. Decide referential actions based on the data model and business requirements, not convenience alone.

### UNION and UNION ALL

**UNION** combines compatible result sets and removes duplicate rows. **UNION ALL** preserves duplicates. The queries must return the same number of columns with compatible data types.

```sql
CREATE TABLE teachers (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    age INTEGER
);

INSERT INTO teachers (first_name, last_name, age)
VALUES ('Sarah', 'Jones', 42), ('Melanie', 'Johnson', 45);

SELECT first_name, last_name FROM students
UNION
SELECT first_name, last_name FROM teachers
ORDER BY last_name, first_name;
```

The name Sarah Jones appears once in the combined result. This does not establish that the records refer to the same person. UNION ALL returns both records and generally avoids the overhead of removing duplicates.

```sql
SELECT first_name, last_name FROM students WHERE age > 25
UNION ALL
SELECT first_name, last_name FROM teachers WHERE age > 40
ORDER BY last_name;
```

Other set operations include INTERSECT (common rows) and EXCEPT (rows from the first query not present in the second).

### Subqueries and common table expressions (CTEs)

A subquery places a SQL query inside another query.

```sql
-- Students whose grades are above the overall average.
SELECT first_name, grade
FROM students
WHERE grade > (SELECT AVG(grade) FROM students);
```

A scalar subquery must return no more than one row. Use IN or EXISTS when checking for multiple matches.

```sql
SELECT s.first_name, s.last_name
FROM students AS s
WHERE EXISTS (
    SELECT 1 FROM enrollments AS e
    WHERE e.student_id = s.id
);
```

A CTE introduces a named query with WITH and can make complex SQL easier to understand.

```sql
WITH enrollment_counts AS (
    SELECT student_id, COUNT(*) AS course_count
    FROM enrollments
    GROUP BY student_id
)
SELECT s.first_name, COALESCE(ec.course_count, 0) AS course_count
FROM students AS s
LEFT JOIN enrollment_counts AS ec ON ec.student_id = s.id;
```

### String functions, conditional logic and NULL values

```sql
SELECT CONCAT(first_name, ' ', last_name) AS full_name,
       UPPER(country) AS country,
       COALESCE(email, 'Not provided') AS email,
       CASE
           WHEN grade IS NULL THEN 'Not graded'
           WHEN grade >= 60 THEN 'Pass'
           ELSE 'Fail'
       END AS result
FROM students;
```

| Expression | Purpose |
| --- | --- |
| CONCAT(a, b) | Joins values as text, ignoring NULL arguments |
| CONCAT_WS(', ', a, b) | Joins values with a separator, skipping NULL values after the separator |
| UPPER() / LOWER() | Changes letter case |
| LENGTH() | Counts characters in text |
| TRIM() | Removes leading and trailing spaces by default |
| COALESCE(a, b) | Returns the first non-null argument |
| NULLIF(a, b) | Returns NULL when a equals b; otherwise returns a |
| CASE WHEN | Provides conditional SQL logic |

NULLIF is useful for avoiding division by zero:

```sql
SELECT 100.0 / NULLIF(0, 0) AS safe_result;
-- Returns NULL instead of raising a division-by-zero error.
```

### Dates and formatting

```sql
SELECT CURRENT_DATE, NOW();
SELECT CURRENT_DATE + 7 AS one_week_later;
SELECT EXTRACT(YEAR FROM CURRENT_DATE) AS current_year;

SELECT AGE(DATE '1961-05-06') AS elapsed_age;
SELECT TO_CHAR(cost, 'FM$999,999,990.00') AS formatted_price
FROM courses;
```

AGE calculates elapsed years, months and days in an interval. For an age in completed years, use EXTRACT(YEAR FROM AGE(birth_date)). Simply subtracting calendar years can be wrong if a birthday has not yet occurred.

TO_CHAR returns text. Keep numerical prices as NUMERIC for calculations and sorting; format them for presentation only.

### Transactions — Protecting data changes

Transactions group changes so they can succeed together or be rolled back. In PostgreSQL, an explicit transaction starts with BEGIN and ends with COMMIT or ROLLBACK.

```sql
BEGIN;

UPDATE students
SET grade = 100
WHERE id = 1;

SELECT * FROM students WHERE id = 1;
ROLLBACK;
```

COMMIT would save the change instead. In a typical autocommit client, each standalone statement is committed automatically unless you begin a transaction explicitly.

| ACID property | Meaning |
| --- | --- |
| **Atomicity** | All operations in the transaction succeed together or are rolled back |
| **Consistency** | Enforced database rules remain satisfied |
| **Isolation*** | Concurrent transactions are controlled by isolation rules |
| **Durability** | A successful commit persists under normal database durability settings |

A PostgreSQL statement error generally aborts the explicit transaction until it is rolled back or recovered through a savepoint. SAVEPOINT allows partial rollback inside a transaction.

### Indexes and EXPLAIN

Indexes can accelerate searches, joins and sorting. They use additional storage and add overhead to writes. Primary-key and unique constraints normally create indexes automatically; referencing foreign-key columns do not automatically receive an index.

```sql
CREATE INDEX idx_students_country ON students(country);
CREATE INDEX idx_enrollments_course ON enrollments(course_id);

EXPLAIN
SELECT * FROM students WHERE country = 'Israel';
```

The query planner may choose a sequential scan for a very small table even when an index exists. EXPLAIN ANALYZE executes the query and reports actual execution statistics; be careful with statements that modify data.

### Views

A view is a named query that can be queried like a table. Ordinary views do not store their results independently.

```sql
CREATE VIEW student_course_details AS
SELECT s.id AS student_id, s.first_name, s.last_name,
       c.title AS course, e.enrolled_on
FROM students AS s
JOIN enrollments AS e ON e.student_id = s.id
JOIN courses AS c ON c.id = e.course_id;

SELECT * FROM student_course_details;
```

A materialized view stores query results and can be refreshed when required.

### ON CONFLICT — Handling duplicate inserts

PostgreSQL supports upserts, which insert rows or handle conflicts using unique constraints.

```sql
INSERT INTO courses (title, hours, cost)
VALUES ('Git Basics', 10, 85.00)
ON CONFLICT (title)
DO UPDATE SET cost = EXCLUDED.cost
RETURNING *;
```

EXCLUDED refers to the proposed row that could not be inserted. Use DO NOTHING if the existing row should remain unchanged.

### Importing and exporting CSV files

COPY transfers data between a PostgreSQL table and a file accessible to the database server, subject to permissions. In psql, \copy instead reads or writes files accessible to the client, useful when working on your laptop.

Example using psql:

```text
\copy students(first_name,last_name,age,grade,email,country) FROM 'C:/Users/Public/students.csv' WITH (FORMAT csv, HEADER true)
\copy students TO 'C:/Users/Public/export_students.csv' WITH (FORMAT csv, HEADER true)
```

The import requires an existing CSV with matching field order and valid data. In pgAdmin, right-click a table and use Import/Export Data to choose the file, format, and columns. Inspect imported records and handle duplicates or invalid data before committing changes.

### PostgreSQL functions

A database function is reusable logic defined inside PostgreSQL. SQL functions can contain SQL expressions or queries; PL/pgSQL functions additionally support variables, conditionals, loops and other procedural features.

General PL/pgSQL structure:

```sql
CREATE OR REPLACE FUNCTION function_name(p_value NUMERIC)
RETURNS NUMERIC
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN p_value * 2;
END;
$$;
```

Parameters specify input values. RETURNS defines the return type. Dollar quoting encloses the function body without escaping ordinary single quotes inside it.

#### Example: Count students by country

```sql
CREATE OR REPLACE FUNCTION count_by_country(p_country VARCHAR)
RETURNS BIGINT
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN (
        SELECT COUNT(*)
        FROM students
        WHERE country = p_country
    );
END;
$$;

SELECT count_by_country('Israel');
```

COUNT returns BIGINT, not INTEGER. The function returns zero when there are no matching students.

#### Example: Calculate a discounted course price

```sql
CREATE OR REPLACE FUNCTION calculate_discount(
    p_title VARCHAR,
    p_discount NUMERIC
)
RETURNS NUMERIC
LANGUAGE plpgsql
AS $$
BEGIN
    IF p_discount IS NULL OR p_discount < 0 OR p_discount > 100 THEN
        RAISE EXCEPTION 'Discount must be between 0 and 100';
    END IF;

    RETURN (
        SELECT ROUND(cost * (1 - p_discount / 100.0), 2)
        FROM courses
        WHERE title = p_title
    );
END;
$$;

SELECT calculate_discount('Git Basics', 10);

SELECT title AS "Course",
       TO_CHAR(cost, 'FM$999,999,990.00') AS "Original Price",
       TO_CHAR(calculate_discount(title, 10),
               'FM$999,999,990.00') AS "Discounted Price"
FROM courses
ORDER BY title;
```

The unique constraint on course titles prevents the scalar subquery returning multiple rows. A nonexistent course returns NULL. Rounding to two decimal places preserves cents.

#### Example: Return an actor's current age

```sql
CREATE OR REPLACE FUNCTION current_age_actor(p_actor_id INTEGER)
RETURNS TABLE (first_name VARCHAR, last_name VARCHAR, age_years INTEGER)
LANGUAGE sql
AS $$
    SELECT a.first_name, a.last_name,
           EXTRACT(YEAR FROM AGE(a.birth_date))::INTEGER
    FROM actors AS a
    WHERE a.actor_id = p_actor_id;
$$;

SELECT * FROM current_age_actor(1);
```

This uses the actors table introduced earlier. Insert an actor first to obtain a result. RETURNS TABLE defines the result columns explicitly. A PL/pgSQL RECORD variable can hold a row of a structure determined at runtime. Inside a PL/pgSQL function, `SELECT ... INTO` assigns query results to variables; outside PL/pgSQL, `SQL SELECT INTO` can create a table. They are different uses of similar syntax.

### JSONB

PostgreSQL can store semi-structured information in JSONB while retaining ordinary relational columns and constraints.

```sql
CREATE TABLE test_results (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    details JSONB NOT NULL
);

INSERT INTO test_results (details)
VALUES ('{"test":"Upload document","status":"Pass","duration":1.2}');

SELECT details->>'test' AS test_name,
       details->>'status' AS status
FROM test_results
WHERE details->>'status' = 'Pass';
```

The -> operator returns a JSON value and ->> returns text. JSONB is useful for flexible metadata, but keep frequently constrained relational attributes in ordinary columns when appropriate.

### Connecting Python to PostgreSQL

**Psycopg** is a Python adapter for PostgreSQL. For a local practice project, install the binary distribution if supported on your platform:

```bash
python -m pip install "psycopg[binary]"
```

Set **DATABASE_URL** in your environment to a connection string for a development role with appropriate permissions. Do not commit credentials to Git.

```python
import os
import psycopg

conninfo = os.environ["DATABASE_URL"]

with psycopg.connect(conninfo) as conn:
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT first_name, grade FROM students WHERE country = %s",
            ("Israel",)
        )
        for row in cursor.fetchall():
            print(row)
```

Always use parameterized queries for user-supplied values. String concatenation and f-strings can introduce SQL injection vulnerabilities. The connection context commits successful work and rolls back on exceptions.

### PostgreSQL and a full-stack application

```text
Frontend (JavaScript / React)
            |
       HTTP / JSON
            |
Backend (FastAPI / Express)
            |
   Parameterized SQL
            |
        PostgreSQL
```

For a test tracker, PostgreSQL could store users, test cases, statuses, execution dates and comments. For a RAG application, it could store document metadata, user questions, retrieval evaluation results, or embeddings using an appropriate extension such as pgvector. FAISS remains a separate vector search library.

### Database testing from a QA perspective

| Test area | Example |
| --- | --- |
| Data integrity | An invalid grade outside 0–100 is rejected |
| Uniqueness | Duplicate email values or enrollments are rejected |
| Referential integrity | A nonexistent course ID cannot be enrolled |
| Null handling | Optional email values may be missing; required names may not |
| Transaction behavior | A failed transaction does not persist partial changes |
| Query correctness | INNER and LEFT JOIN return the expected students |
| Boundaries | Grades 0 and 100 are accepted |
| Security | User input is passed as SQL parameters |
| Performance | Investigate slow queries with EXPLAIN |
| Import/export | CSV values, encoding and record counts are preserved |

### Backups and restoring data

Use pg_dump to create a logical backup of a database and pg_restore to restore a custom-format archive into an appropriate target database.

```bash
pg_dump -U postgres -Fc -f school.backup school
# Restore only into an intentionally prepared target database.
pg_restore -U postgres -d school_restore school.backup
```

The restore database must exist first. Verify restoration in a separate environment rather than assuming that a backup file alone guarantees recoverability.

### SQL command categories

| Category | Description | Common commands |
| --- | --- | --- |
| DDL | Data Definition Language — schema structure | CREATE, ALTER, DROP, TRUNCATE |
| DML | Data Manipulation Language — modify data | INSERT, UPDATE, DELETE |
| DQL | Data Query Language — retrieve data | SELECT |
| TCL | Transaction Control Language | BEGIN, COMMIT, ROLLBACK, SAVEPOINT |
| DCL | Data Control Language — access permissions | GRANT, REVOKE |

CREATE ROLE, GRANT and REVOKE allow database administrators to manage access. Use a dedicated least-privilege application role rather than operating an application as the postgres superuser.

### Common mistakes to avoid

- Running DELETE or UPDATE without verifying the WHERE condition.
- Using single quotes for column identifiers or double quotes for ordinary string literals.
- Comparing values with = NULL instead of IS NULL.
- Forgetting that INNER JOIN excludes unmatched records.
- Using a scalar subquery that can return multiple rows.
- Confusing SQL SELECT INTO with variable assignment inside PL/pgSQL.
- Rounding monetary values to whole numbers when cents are required.
- Using string formatting instead of parameterized SQL for user input.
- Assuming an index is automatically applied to every foreign key.
- Using destructive schema changes against the main practice database without considering later examples.

### Recommended learning order

1. Databases, tables, rows, columns, and data types.
2. CREATE TABLE and constraints.
3. INSERT, SELECT, UPDATE and DELETE (CRUD).
4. Filtering, ordering and aggregate functions.
5. GROUP BY and HAVING.
6. Relationships, primary keys, foreign keys and JOINs.
7. UNION, subqueries and CTEs.
8. Transactions, referential actions, and testing.
9. Functions, views, indexes, JSONB and CSV handling.
10. Connecting a Python or JavaScript backend to PostgreSQL.

For further reading, consult the [official PostgreSQL documentation](https://www.postgresql.org/docs/). The PostgreSQL tutorial and SQL language reference are particularly useful when practicing these topics.

## Node.js

Node.js is an open-source, cross-platform JavaScript runtime that allows JavaScript to execute outside a web browser. It uses the V8 JavaScript engine together with operating-system and networking APIs, making it useful for backend servers, REST APIs, command-line utilities, automation, and application development tools. Its event-driven, asynchronous design allows a server to handle many I/O operations concurrently without creating a separate JavaScript thread for every request.

Node.js is a runtime, not a programming language or a web framework. JavaScript is the language, Node.js runs it, and Express.js is a framework that simplifies building servers and APIs on top of Node.js. Node.js is also used locally to run frontend development tools such as Vite.

### JavaScript in the browser versus Node.js

| Concept | Browser JavaScript | Node.js |
| --- | --- | --- |
| Execution environment | Web browser | Server, local computer, container, or another supported environment |
| Main tasks | User interfaces, DOM interaction, browser events | APIs, server logic, files, automation, development tools |
| DOM | document and window available | No browser DOM or window by default |
| File access | Restricted browser file APIs | Operating-system files through the fs module, subject to permissions |
| Main global object | globalThis / window | globalThis |
| Module system | ES modules | CommonJS and ES modules |
| Networking | Browser fetch with browser security restrictions | HTTP clients, servers, fetch, sockets |
| Database access | Normally through a backend API | Can connect directly to databases using drivers |
| Package management | Often uses npm and a build tool | npm and other package managers |

Never embed database credentials or private API keys in frontend JavaScript. Keep them on the backend.

### Installation and running a program

Install a supported Node.js LTS release for your operating system. Node.js distributions commonly include npm.

```bash
node --version
npm --version
```

Create a file called hello.cjs.

```javascript
console.log("Hello from Node.js");
```

Run it from the terminal:

```bash
node hello.cjs
```

Entering node without a filename opens its interactive REPL (Read-Evaluate-Print Loop). Enter .exit to leave it.

### Creating a Node.js project

```bash
mkdir node-practice
cd node-practice
npm init -y
```

npm init creates package.json; the -y option accepts default answers. Without -y, npm asks questions about the project.

| Field | Description |
| --- | --- |
| name | Package name; new npm package names cannot contain uppercase letters |
| version | Package version, commonly following semantic versioning |
| description | Short explanation of the package |
| main | Traditional package entry point when imported |
| type | Determines how .js files are interpreted in the package |
| scripts | Named commands to run with npm |
| repository | Source repository location |
| keywords | Keywords describing the package |
| author | Package author |
| license | Package license |
| dependencies | Packages required by the application at runtime |
| devDependencies | Packages needed primarily for development and testing |

For the CommonJS examples in these notes, explicitly configure the project as CommonJS. Files ending in .cjs are always CommonJS; files ending in .mjs are ES modules.

```bash
npm pkg set type=commonjs
```

### package.json and npm scripts

Example package.json for a small application:

```json
{
  "name": "node-practice",
  "version": "1.0.0",
  "private": true,
  "description": "A Node.js practice project",
  "main": "index.js",
  "type": "commonjs",
  "scripts": {
    "start": "node index.js",
    "dev": "node --watch index.js",
    "test": "node --test"
  }
}
```

```bash
npm start
npm run dev
npm test
```

npm start and npm test are special built-in script shortcuts. Use npm run for custom script names. The main field does not by itself determine what npm start executes; the start script does.

### npm — Node Package Manager

npm is a package manager and package registry ecosystem. It installs libraries, records dependencies, executes scripts, and helps reproduce project environments.

| Command | Purpose |
| --- | --- |
| npm install | Install dependencies recorded in package.json |
| npm install express | Install a runtime dependency |
| npm install -D nodemon | Install a development dependency |
| npm install express@5 | Install a compatible version from the specified major release |
| npm install package@latest | Install the release associated with the latest tag |
| npm install -g package | Install a package globally |
| npm uninstall express | Remove a package |
| npm ls --depth=0 | List top-level installed packages |
| npm outdated | Report available updates |
| npm update | Update packages within configured version ranges |
| npm ci | Clean, reproducible install from a compatible lockfile |
| npm audit | Report known dependency advisories |
| npm run | List available scripts |

Common aliases include npm i, npm un, npm ls, npm up and npm t. Prefer local development dependencies to globally installed tools when collaborating.

### Dependencies and semantic versioning

Version numbers usually follow MAJOR.MINOR.PATCH, such as 2.4.1.

| Version range | Meaning |
| --- | --- |
| 2.4.1 | Exact version |
| ^2.4.1 | Compatible updates below 3.0.0, with special rules for 0.x |
| ~2.4.1 | Patch updates within 2.4.x |
| latest | Registry tag selected by the package publisher |

package-lock.json records resolved dependency versions and should normally be committed along with package.json. npm update does not necessarily install the latest breaking major release. Review update effects and run tests before accepting them.

### npx and development tools

npx runs package executables and can obtain missing packages when necessary. It is useful for scaffolding projects or invoking development tools.

```bash
npx tsc --version
npx knex --help
```

Install the intended packages locally before using these commands (typescript and knex respectively). Only execute packages you trust, since package commands can execute arbitrary code.

For React, the older create-react-app setup in the original notes is no longer the recommended starting point. A simple learning project can use Vite:

```bash
npm create vite@latest my-react-app -- --template react
```

### Restarting a server automatically

A server must restart to pick up code changes unless a development tool handles this automatically. Modern Node.js supports watch mode:

```bash
node --watch index.js
```

Nodemon is another option:

```bash
npm install --save-dev nodemon
npx nodemon index.js
```

Use watch mode or nodemon for development, not as a substitute for production process supervision.

### Git, node_modules and configuration

Installed packages are stored in node_modules. Do not commit this directory; it can be reconstructed using npm ci or npm install.

Example .gitignore:

```gitignore
node_modules/
.env
.env.local
coverage/
dist/
*.log
```

Commit package.json, package-lock.json, your source files and a non-secret .env.example. If node_modules is already tracked, git rm -r --cached node_modules removes it from Git's index without deleting the local files. Never commit actual environment credentials.

### Node.js modules

A module is a reusable unit of code with its own scope. It can export functions, objects or values and import functionality from other modules.

| Module type | Example |
| --- | --- |
| Built-in module | node:fs, node:path, node:http |
| Local module | ./pizza.cjs |
| Third-party module | express, knex, pg |

Built-in modules are available without installing npm packages, but normally need to be imported to use their APIs.

### CommonJS

CommonJS uses require() and module.exports. The following two files demonstrate the pizza example from the course.

**pizza.cjs**

```javascript
function makePizza(size, ...toppings) {
    console.log("Making a " + size + "-inch pizza:");
    for (const topping of toppings) {
        console.log("- " + topping);
    }
}

module.exports = { makePizza };
```

**order.cjs**

```javascript
const { makePizza } = require("./pizza.cjs");

makePizza(16, "pepperoni");
makePizza(12, "mushrooms", "green peppers", "extra cheese");
```

Run node order.cjs after saving both files in the same folder. exports.someFunction is a shorthand for adding a property to module.exports. Assigning a completely new object to exports alone does not replace module.exports.

### ES modules (ESM)

ES modules use import and export. Use .mjs or set "type": "module" in package.json for .js files. An experimental-modules flag is not required for ordinary ESM on modern Node.js.

**greeting.mjs**

```javascript
export function greeting(name) {
    return "Hello " + name;
}

export const language = "English";
```

**app.mjs**

```javascript
import { greeting } from "./greeting.mjs";
console.log(greeting("Barry"));

const moduleNamespace = await import("./greeting.mjs");
console.log(moduleNamespace.greeting("John"));
```

Dynamic import() returns a promise that resolves to the module namespace. Use the named export from that object. Top-level await is available in ES modules.

| Feature | CommonJS | ES modules |
| --- | --- | --- |
| Import | require("./math.cjs") | import { add } from "./math.mjs" |
| Export named members | module.exports = { add } | export function add() {} |
| Default export | module.exports = value | export default value |
| Module extension | .cjs | .mjs |
| Top-level await | Not available | Available |
| Loading | require ordinarily loads synchronously | Static imports are linked before module evaluation; import() is asynchronous |

### Global and module-specific objects

| Name | Purpose |
| --- | --- |
| globalThis | Access the global object |
| process | Environment, arguments, process information and exit code |
| console | Logging |
| Buffer | Working with binary data |
| setTimeout / setInterval | Schedule callbacks |
| __dirname | Directory of the current CommonJS module |
| __filename | Absolute path of the current CommonJS module |
| require / module / exports | CommonJS module functionality |

__dirname, __filename, require, module and exports are module-scoped CommonJS features, not universal globals. In ESM you can derive the directory from import.meta.url using fileURLToPath() and path.dirname().

```javascript
// CommonJS file
console.log(__filename);
console.log(__dirname);
console.log(process.cwd());
console.log(process.argv.slice(2));
```

__dirname refers to the module's directory; process.cwd() refers to the current working directory, which can be different.

### Built-in modules

| Module | Purpose |
| --- | --- |
| node:fs / node:fs/promises | File and directory operations |
| node:path | Portable file path operations |
| node:http / node:https | HTTP and HTTPS networking |
| node:url | URL handling |
| node:os | Operating-system information |
| node:events | Event emitters |
| node:stream | Processing data in chunks |
| node:crypto | Cryptographic primitives and secure randomness |
| node:util | Utilities |
| node:test / node:assert | Testing and assertions |
| node:worker_threads | Running JavaScript work on worker threads |

### The path module

```javascript
const path = require("node:path");

const file = "/data/products/products.json";
console.log(path.posix.basename(file)); // products.json
console.log(path.posix.extname(file)); // .json
console.log(path.join("data", "products", "products.json"));
console.log(path.resolve("data", "products.json"));
```

path.join combines path components; path.resolve produces an absolute path using the working directory when necessary. Paths may differ between Windows and Unix-like systems. Do not blindly join untrusted user input into filesystem paths.

### The fs module — callbacks, synchronous and promise APIs

The filesystem module can read, write, append, rename and inspect files and directories.

| API | Style | Typical use |
| --- | --- | --- |
| fs.readFile() | Asynchronous callback | Traditional event-driven code |
| fs.readFileSync() | Synchronous/blocking | Small startup tasks and scripts |
| fs.promises.readFile() | Promise | Modern async/await code |

Example using callbacks:

```javascript
const fs = require("node:fs");

fs.readFile("menu.txt", "utf8", (err, data) => {
    if (err) {
        console.error(err.message);
        return;
    }
    console.log(data);
});
```

The example expects an existing menu.txt in the working directory. Node callbacks commonly receive an error as their first argument. An unsuccessful read must be handled before accessing data.

### File and directory operations with async/await

The following self-contained practice script uses a unique temporary directory to avoid overwriting existing files.

```javascript
const fs = require("node:fs/promises");
const path = require("node:path");
const os = require("node:os");

async function menuDemo() {
    const folder = await fs.mkdtemp(path.join(os.tmpdir(), "menu-demo-"));
    const file = path.join(folder, "menu.txt");

    await fs.writeFile(file, "House Salad\n", "utf8");
    await fs.appendFile(file, "Caesar Salad\n", "utf8");

    const data = await fs.readFile(file, "utf8");
    console.log(data);

    console.log(await fs.readdir(folder));

    const renamed = path.join(folder, "restaurant-menu.txt");
    await fs.rename(file, renamed);

    // Remove only the temporary example file and empty directory.
    await fs.unlink(renamed);
    await fs.rmdir(folder);
}

menuDemo().catch(error => {
    console.error(error.message);
    process.exitCode = 1;
});
```

Await each operation that depends on the preceding one. Your original writeFile and readFile examples started both operations independently, which could cause the read to occur before the write was finished.

| Method | Purpose |
| --- | --- |
| readFile() | Read a file |
| writeFile() | Create or overwrite a file |
| appendFile() | Append content or create a new file |
| mkdir() | Create a directory |
| readdir() | List directory entries |
| rename() | Rename or move a file, subject to OS rules |
| unlink() | Remove a file |
| rmdir() | Remove an empty directory |
| stat() | Read file metadata |
| access() | Check accessibility |
| open() | Open a file handle |
| rm() | Remove a file or directory with configured options |

Do not use deprecated fs.exists() for deciding whether to open or write files; directly attempt the operation and handle errors to avoid a race.

### File opening flags

| Flag | Purpose |
| --- | --- |
| r | Read existing file |
| r+ | Read and write existing file |
| w | Create or truncate a file for writing |
| w+ | Create or truncate for reading and writing |
| wx | Write only if the file does not already exist |
| a | Append, creating the file if missing |
| a+ | Read and append |
| ax | Create for append only if the file does not already exist |

Flags containing w can overwrite existing content. The synchronous JavaScript methods and OS synchronous-I/O flags such as rs address different concerns.

### Asynchronous programming and the event loop

Node.js executes JavaScript callbacks on its main event-loop thread. Many non-blocking network and file operations are handled by the operating system or a worker pool, allowing Node.js to respond to other work while waiting for results. CPU-intensive JavaScript still blocks the main thread unless it is moved elsewhere, for example to a worker thread or another process.

```javascript
console.log("Start");

setTimeout(() => {
    console.log("Timer");
}, 0);

Promise.resolve().then(() => {
    console.log("Promise");
});

console.log("End");

// Start
// End
// Promise
// Timer
```

A timeout of zero milliseconds schedules a callback; it does not execute it immediately.

### Promises, error handling and concurrent work

```javascript
const { setTimeout: delay } = require("node:timers/promises");

async function run() {
    try {
        const results = await Promise.all([
            delay(100, "First result"),
            delay(50, "Second result")
        ]);
        console.log(results); // ["First result", "Second result"]
    } catch (error) {
        console.error(error.message);
    }
}
run();
```

Promise.all starts independent operations together and preserves the input order of successful results. It rejects if one rejects; it does not automatically cancel the remaining operations. Promise.allSettled() returns an outcome for each promise.

### Events and EventEmitter

```javascript
const { EventEmitter } = require("node:events");

const emitter = new EventEmitter();
emitter.on("testCompleted", test => {
    console.log(test.name + ": " + test.status);
});

emitter.emit("testCompleted", { name: "Search API", status: "Pass" });
```

`on()` registers a listener; once() registers a listener invoked at most once. EventEmitter listeners run synchronously when emit() is called, even though events may originate from asynchronous operations. Handle error events appropriately.

### Streams and buffers

Buffers represent binary data. Streams allow processing large data in chunks, avoiding loading everything into memory at once.

```javascript
const { Readable } = require("node:stream");

async function readChunks() {
    const source = Readable.from(["First chunk\n", "Second chunk\n"]);
    for await (const chunk of source) {
        process.stdout.write(chunk);
    }
}
readChunks().catch(console.error);
```

Streams are useful for large files, uploads and downloads. Use stream.pipeline() for connecting streams with proper error propagation and backpressure handling.

### Creating an HTTP server without Express

Save this as server.cjs.

```javascript
const http = require("node:http");

const server = http.createServer((req, res) => {
    if (req.method === "GET" && req.url === "/") {
        res.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
        return res.end("Hello world");
    }

    res.writeHead(404, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ error: "Not found" }));
});

server.listen(5000, "127.0.0.1", () => {
    console.log("Server running on http://127.0.0.1:5000");
});
```

Run `node server.cjs` and open the printed URL or use Postman. Stop the server with Ctrl+C. Binding to 127.0.0.1 restricts this practice server to the local machine.

### Express.js — Getting started

Express is a Node.js web framework that simplifies routing, middleware, HTTP responses and API development.

```bash
npm install express@5
```

Save this example as index.js in your CommonJS project:

```javascript
const express = require("express");
const app = express();

app.use(express.json());

const users = [
    { id: 1, firstName: "Noa", lastName: "Cohen", country: "Israel" },
    { id: 2, firstName: "Liam", lastName: "Wilson", country: "Canada" }
];

app.get("/users", (req, res) => {
    res.json(users);
});

app.listen(3002, "127.0.0.1", () => {
    console.log("Server running on http://127.0.0.1:3002/users");
});
```

express.json() parses JSON request bodies with an appropriate Content-Type. Express does not automatically validate the resulting values.

### HTTP, REST and CRUD

A REST-style API models resources using URLs and HTTP methods. CRUD means Create, Read, Update and Delete.

| CRUD operation | HTTP method | Example | SQL equivalent |
| --- | --- | --- | --- |
| Create | POST | /api/books | INSERT |
| Read all | GET | /api/books | SELECT |
| Read one | GET | /api/books/1 | SELECT with WHERE |
| Replace | PUT | /api/books/1 | UPDATE |
| Partial update | PATCH | /api/books/1 | UPDATE |
| Delete | DELETE | /api/books/1 | DELETE |

GET should not intentionally modify persistent application data. PUT generally represents replacement; PATCH represents a partial modification. Repeated DELETE requests can return different status codes while leaving the resource absent (idempotent intended effect).

### HTTP status codes

| Code | Meaning |
| --- | --- |
| 200 | OK |
| 201 | Created |
| 204 | Success with no response body |
| 400 | Bad Request |
| 401 | Authentication required or failed |
| 403 | Forbidden |
| 404 | Not Found |
| 409 | Conflict |
| 415 | Unsupported Media Type |
| 422 | Unprocessable Content |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

### Route parameters, query parameters and request bodies

```javascript
const express = require("express");
const app = express();
app.use(express.json());

app.get("/books/:id", (req, res) => {
    res.json({ id: req.params.id, format: req.query.format || "summary" });
});

app.post("/books", (req, res) => {
    if (typeof req.body?.title !== "string" || !req.body.title.trim()) {
        return res.status(400).json({ error: "Title is required" });
    }
    res.status(201).json({ title: req.body.title.trim() });
});

app.listen(3000, "127.0.0.1");
```

A GET request to /books/1?format=full supplies req.params.id and req.query.format. A POST request with JSON and Content-Type: application/json supplies req.body. Treat all three as untrusted user input.

### Middleware

**Middleware** executes during the request-response lifecycle. It can inspect or transform requests, authorize access, produce a response, or call next() to continue to the next matching handler. Order matters.

```javascript
const express = require("express");
const app = express();

app.use((req, res, next) => {
    console.log(req.method, req.path);
    next();
});

app.use(express.json({ limit: "100kb" }));

app.get("/health", (req, res) => {
    res.json({ status: "ok" });
});

app.listen(3000, "127.0.0.1");
```

| Middleware / library | Purpose |
| --- | --- |
| `express.json()` | Parse JSON bodies |
| `express.urlencoded()` | Parse URL-encoded forms |
| `body-parser` | Additional body parsing utilities; does not parse multipart forms |
| `multer` | Handle multipart file uploads |
| `morgan` | HTTP request logging |
| `helmet` | Set helpful HTTP security headers |
| `cors` | Configure browser cross-origin access |
| `express-rate-limit` | Restrict request rates |
| `compression` | Compress suitable HTTP responses |
| `express-session` | Manage server-side sessions |
| `winston` | Structured application logging |

### Express Router and project organization

A router helps separate endpoints into manageable files.

**routes.cjs**

```javascript
const { Router } = require("express");
const router = Router();

router.get("/", (req, res) => {
    res.json([{ id: 1, title: "Casino Royale" }]);
});

module.exports = router;
```

**index.js**

```javascript
const express = require("express");
const booksRouter = require("./routes.cjs");

const app = express();
app.use("/api/books", booksRouter);
app.listen(3000, "127.0.0.1");
```

A larger project might separate routes, controllers, services, data access, middleware and tests.

### MVC and backend architecture

**MVC** stands for Model, View and Controller. It separates the data and application behavior from the presentation and request-handling logic.

| Component | Responsibility | Example |
| --- | --- | --- |
| Model | Data and domain rules, often including database access | Student model or database queries |
| View | Presentation of data | HTML template or React frontend |
| Controller | Coordinates request input, application operations and the response | Express handler returning students as JSON |
| Route | Maps HTTP methods and paths to handlers | GET /api/students |
| Service (optional layer) | Reusable application or business logic | Validate an enrollment request |

A REST API may have no server-rendered view; the client application renders the returned JSON. Separating the controller and data-access code makes unit and integration testing easier.

```text
HTTP request → Route → Controller → Service / Model → Database
                  ← JSON or other response ←
```

### Error handling

Express error middleware takes four parameters: error, req, res and next. Register it after the ordinary routes. Express 5 forwards rejected promises returned by async handlers to error handling automatically; explicit try/catch with next(error) is also useful.

```javascript
const express = require("express");
const app = express();

app.get("/example", (req, res, next) => {
    try {
        throw new Error("Illustrative error");
    } catch (error) {
        next(error);
    }
});

app.use((req, res) => {
    res.status(404).json({ error: "Not found" });
});

app.use((error, req, res, next) => {
    if (res.headersSent) return next(error);
    console.error(error.message);
    const status = error.status === 400 ? 400 :
        error.status === 413 ? 413 : 500;
    res.status(status).json({ error: "Request could not be processed" });
});

app.listen(3000, "127.0.0.1");
```

Do not expose stack traces or credentials to clients. Log appropriate diagnostic detail securely on the server.

### Complete CRUD API — Book collection

This independent example implements all five common operations. Save it as books-api.cjs.

```javascript
const express = require("express");
const app = express();
app.use(express.json({ limit: "100kb" }));

let books = [
    { id: 1, title: "Casino Royale" },
    { id: 2, title: "Goldfinger" }
];
let nextId = 3;

function validTitle(title) {
    return typeof title === "string" &&
        title.trim().length > 0 && title.trim().length <= 200;
}

app.get("/api/books", (req, res) => {
    res.json(books);
});

app.get("/api/books/:id", (req, res) => {
    const book = books.find(b => b.id === Number(req.params.id));
    if (!book) return res.status(404).json({ error: "Book not found" });
    res.json(book);
});

app.post("/api/books", (req, res) => {
    if (!validTitle(req.body?.title)) {
        return res.status(400).json({ error: "Valid title required" });
    }

    const book = { id: nextId++, title: req.body.title.trim() };
    books.push(book);
    res.location("/api/books/" + book.id).status(201).json(book);
});

app.put("/api/books/:id", (req, res) => {
    const book = books.find(b => b.id === Number(req.params.id));
    if (!book) return res.status(404).json({ error: "Book not found" });
    if (!validTitle(req.body?.title)) {
        return res.status(400).json({ error: "Valid title required" });
    }

    book.title = req.body.title.trim();
    res.json(book);
});

app.delete("/api/books/:id", (req, res) => {
    const index = books.findIndex(b => b.id === Number(req.params.id));
    if (index === -1) {
        return res.status(404).json({ error: "Book not found" });
    }

    books.splice(index, 1);
    res.status(204).end();
});

app.use((req, res) => res.status(404).json({ error: "Not found" }));
app.use((err, req, res, next) => {
    if (res.headersSent) return next(err);
    const status = err.status === 400 ? 400 : err.status === 413 ? 413 : 500;
    res.status(status).json({ error: "Request could not be processed" });
});

if (require.main === module) {
    app.listen(3000, "127.0.0.1", () => {
        console.log("Books API: http://127.0.0.1:3000/api/books");
    });
}

module.exports = app;
```

The standalone API uses an in-memory array. Restarting resets the data. nextId avoids generating duplicate IDs after deletions, unlike books.length + 1. This is a learning example, not a publicly deployable authenticated service.

### Calling external APIs — fetch and Axios

Modern Node.js includes `fetch`. It can call external APIs without a separate HTTP client package.

```javascript
async function loadPost() {
    const response = await fetch(
        "https://jsonplaceholder.typicode.com/posts/1",
        { signal: AbortSignal.timeout(10000) }
    );

    if (!response.ok) {
        throw new Error("HTTP error: " + response.status);
    }

    const post = await response.json();
    console.log(post.title);
}

loadPost().catch(error => console.error(error.message));
```

`fetch` does not reject merely because the server responds with a 4xx or 5xx status. Axios usually rejects non-success HTTP responses according to its status configuration.

```bash
npm install axios
```

```javascript
const axios = require("axios");

async function loadPost() {
    const response = await axios.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        { timeout: 10000 }
    );
    console.log(response.data.title);
}

loadPost().catch(error => console.error(error.message));
```

These examples require network access. In applications, validate remote data, set sensible timeouts and handle failures without exposing secrets.

### Environment variables and dotenv

Configuration should be stored separately from application logic. Node.js exposes environment variables through process.env. They are strings or undefined.

```bash
npm install dotenv
```

**.env.example**

```dotenv
PORT=3000
DATABASE_URL=postgresql://school_app:CHANGE_ME@localhost:5432/school
```

Create your own untracked .env file with real local settings.

```javascript
require("dotenv").config();

const port = Number(process.env.PORT ?? 3000);
if (!Number.isInteger(port) || port < 1 || port > 65535) {
    throw new Error("Invalid PORT");
}
console.log(port);
```

Modern Node.js also supports node --env-file=.env index.js. Use either appropriate environment loading approach; do not put private credentials in frontend files.

### Connecting Node.js to PostgreSQL with pg

The pg package provides a PostgreSQL client and connection pools.

```bash
npm install pg dotenv
```

Using the school database from the PostgreSQL section, set DATABASE_URL to a working connection string for a dedicated development role with appropriate privileges.

```javascript
require("dotenv").config();
const { Pool } = require("pg");

if (!process.env.DATABASE_URL) throw new Error("DATABASE_URL required");
const pool = new Pool({ connectionString: process.env.DATABASE_URL });

async function findStudents(country) {
    const result = await pool.query(
        "SELECT first_name, last_name, grade FROM students WHERE country = $1",
        [country]
    );
    return result.rows;
}

async function main() {
    try {
        console.log(await findStudents("Israel"));
    } finally {
        await pool.end();
    }
}

main().catch(console.error);
```

Use parameterized queries. A connection pool reuses connections rather than opening a new connection for every request. In a long-running server, keep the pool open until graceful shutdown; do not close it after each request.

### Knex.js — Database query builder

**Knex** is a SQL query builder for JavaScript, not an ORM or a database engine. It uses drivers such as pg to communicate with PostgreSQL.

```bash
npm install knex pg dotenv
```

**db.cjs**

```javascript
require("dotenv").config();
const knex = require("knex");

if (!process.env.DATABASE_URL) throw new Error("DATABASE_URL required");

module.exports = knex({
    client: "pg",
    connection: process.env.DATABASE_URL
});
```

**find-students.cjs**

```javascript
const db = require("./db.cjs");

async function main() {
    try {
        const students = await db("students")
            .select("id", "first_name", "last_name", "grade")
            .where("country", "Israel")
            .andWhere("age", ">", 21)
            .orderBy("last_name", "asc");

        console.log(students);
    } finally {
        await db.destroy();
    }
}
main().catch(console.error);
```

| SQL | Knex |
| --- | --- |
| SELECT * FROM students | db("students").select("*") |
| WHERE id = 1 | .where("id", 1) |
| AND grade > 80 | .andWhere("grade", ">", 80) |
| ORDER BY last_name | .orderBy("last_name", "asc") |
| INSERT | .insert({ first_name: "Sarah", last_name: "Jones" }) |
| UPDATE | .where("id", 1).update({ grade: 90 }) |
| DELETE | .where("id", 1).del() |
| RETURNING id | .returning("id") |

These are illustrative query fragments; perform writes only against your practice data. Do not perform UPDATE or DELETE as GET routes.

### Express and Knex integration

```javascript
const express = require("express");
const db = require("./db.cjs");
const app = express();

app.get("/api/students", async (req, res) => {
    const country = req.query.country ?? "Israel";
    if (typeof country !== "string") {
        return res.status(400).json({ error: "Invalid country" });
    }

    const students = await db("students")
        .select("id", "first_name", "last_name", "grade")
        .where("country", country);
    res.json(students);
});

app.use((err, req, res, next) => {
    if (res.headersSent) return next(err);
    console.error(err.message);
    res.status(500).json({ error: "Database request failed" });
});

app.listen(3000, "127.0.0.1");
```

This assumes Express 5 and the db.cjs configuration above. The database executes the query and returns records, Knex handles the query construction, and Express exposes the result as JSON.

### Knex migrations and seeds

A migration makes a controlled database schema change; a seed populates a development or test database with example data.

```bash
npx knex init
npx knex migrate:make create_practice_books
npx knex migrate:latest
npx knex seed:make practice_books
npx knex seed:run
```

Before running migrations, edit the generated `knexfile.js` to use the correct development connection and client pg, preferably from DATABASE_URL. Use a separate test database for seeds and migrations.

Example migration:

```javascript
exports.up = function (knex) {
    return knex.schema.createTable("practice_books", table => {
        table.increments("id").primary();
        table.string("title", 200).notNullable().unique();
    });
};

exports.down = function (knex) {
    return knex.schema.dropTable("practice_books");
};
```

Example seed:

```javascript
exports.seed = async function (knex) {
    await knex("practice_books")
        .insert([{ title: "Casino Royale" }, { title: "Goldfinger" }])
        .onConflict("title").ignore();
};
```

A migration usually exports up and down; a seed normally exports seed, not seed and down. Seed scripts may be run repeatedly, so design them deliberately. Migration rollback may destroy data depending on down; never run it blindly on production.

### Backend security — Authentication and authorization

Authentication establishes identity; authorization determines which actions that identity may perform. Protect every sensitive server endpoint independently of the frontend.

| Concept | Purpose |
| --- | --- |
| Password hashing | Store password hashes, not plaintext passwords |
| Session | Maintain server-side state across requests, often via a session-ID cookie |
| JWT | A token representing claims that can be verified when properly signed and validated |
| OAuth 2.0 | Delegated access to a service without sharing the user's password with the application |
| OpenID Connect | Adds an identity/authentication layer on top of OAuth 2.0 |
| TLS / HTTPS | Protects the connection in transit |
| CORS | Controls browser cross-origin access to responses |
| CSRF | Unwanted authenticated browser requests, commonly involving cookies |
| Rate limiting | Reduces excessive request traffic and some abuse |

### Password hashing with bcrypt

```bash
npm install bcrypt
```

```javascript
const bcrypt = require("bcrypt");

async function demo() {
    // A synthetic example password, not a real user's secret.
    const password = "demo-only-password";
    const hash = await bcrypt.hash(password, 12);
    console.log(await bcrypt.compare(password, hash)); // true
}
demo().catch(console.error);
```

Salted password hashing is one-way, unlike encryption. Store the resulting hash and verify submitted passwords using the library. Use reviewed password-handling practices, account protections, and appropriate resource settings for production. Do not log actual passwords.

### Sessions, JWT and OAuth

A **session-based login** generally creates a server-side session associated with a cookie. express-session can manage sessions, but its default in-memory store is not appropriate for production. Use a suitable persistent session store, expiration controls and appropriate cookie attributes, and regenerate the session identifier after authentication.

A **signed JWT** commonly contains a header, payload and signature. Ordinary signed JWT payloads are readable and should not contain passwords or secrets. A server must validate the signature, allowed algorithm, expiration, issuer, audience and applicable claims before trusting it. Decoding is not verification. The jsonwebtoken library is one option. Treat tokens as sensitive credentials.

**OAuth 2.0** is an authorization framework, not by itself a user authentication protocol. OpenID Connect is used for identity. Well-maintained provider SDKs or Passport strategies can simplify integration. Use provider-recommended flows rather than constructing your own authentication protocol.

### Helmet, CORS and rate limiting

```bash
npm install helmet cors express-rate-limit
```

```javascript
const express = require("express");
const helmet = require("helmet");
const cors = require("cors");
const { rateLimit } = require("express-rate-limit");

const app = express();

app.use(helmet());
app.use(cors({ origin: "http://localhost:5173" }));
app.use(rateLimit({ windowMs: 60000, limit: 100 }));
app.use(express.json({ limit: "100kb" }));

app.get("/health", (req, res) => res.json({ status: "ok" }));

app.listen(3000, "127.0.0.1");
```

This demonstrates local development configuration, not comprehensive security. CORS is a browser policy and is not authentication or authorization. Distributed deployments need appropriate shared rate-limit storage and carefully configured proxy trust. Helmet sets multiple useful headers; do not rely on the obsolete X-XSS-Protection header for XSS protection.

### CSRF protection, HTTPS and logging

**CSRF protection** is particularly important when a browser automatically includes authentication cookies. Use a maintained protection approach suited to the application's architecture, such as framework-provided CSRF tokens, with suitable cookie settings and origin validation as additional safeguards. The old csurf middleware mentioned in the class quiz is deprecated and should not be selected for new applications.

Use HTTPS with correctly configured TLS certificates in production, often terminated at a trusted reverse proxy or hosting platform. Compression can reduce response sizes, but must be configured safely for sensitive responses. Morgan can log HTTP requests and Winston can manage structured logs; avoid recording passwords, tokens or sensitive request bodies.

### Testing Node.js APIs from a QA perspective

Use the built-in node:test runner and Supertest to test the in-memory Books API without starting its standalone server.

```bash
npm install --save-dev supertest
```

**books.test.cjs** (next to books-api.cjs):

```javascript
const test = require("node:test");
const assert = require("node:assert/strict");
const request = require("supertest");
const app = require("./books-api.cjs");

test("GET /api/books returns a list", async () => {
    const response = await request(app).get("/api/books").expect(200);
    assert.ok(Array.isArray(response.body));
});

test("unknown book returns 404", async () => {
    await request(app).get("/api/books/999999").expect(404);
});

test("POST rejects an empty title", async () => {
    await request(app).post("/api/books").send({ title: "" }).expect(400);
});

test("create, update and delete a book", async () => {
    const created = await request(app)
        .post("/api/books").send({ title: "Moonraker" }).expect(201);
    const id = created.body.id;

    await request(app)
        .put("/api/books/" + id).send({ title: "Moonraker updated" }).expect(200);

    await request(app).delete("/api/books/" + id).expect(204);
    await request(app).get("/api/books/" + id).expect(404);
});
```

Run node --test or npm test if the test script was configured.

| Test area | Example |
| --- | --- |
| Positive test | GET returns expected records and status code |
| Negative test | Invalid title returns 400 |
| Boundary test | Title at maximum length is accepted; longer titles rejected |
| CRUD lifecycle | Create, retrieve, update and delete |
| Data integrity | No duplicate IDs after deletion and creation |
| Error handling | Malformed JSON does not crash the server |
| Authorization | One user cannot access another user's protected data |
| Database integration | SQL records agree with API responses |
| Concurrent requests | Detect duplicate or lost writes |
| Performance | Check response times under realistic traffic |

Use a dedicated database in integration tests, reset fixtures predictably, and avoid destructive tests on production data. Postman, Cypress, Playwright and other tools can also exercise HTTP APIs.

### Node.js, TypeScript and frontend integration

Node.js can run JavaScript generated from TypeScript. A conventional project uses the TypeScript compiler:

```bash
npm install --save-dev typescript @types/node
npx tsc --init
```

Compile with npx tsc and execute the generated JavaScript using node. Set compiler/module settings consistently with your project. Some Node versions can directly execute supported TypeScript syntax by stripping types, but this is not equivalent to full type checking and has limitations. For learning, explicitly run the compiler's type checks.

A common full-stack architecture:

```text
React / JavaScript / TypeScript frontend
                    |
                HTTP / JSON
                    |
              Node.js + Express
                    |
                pg / Knex
                    |
                PostgreSQL
```

A Node.js backend could also call a Python FastAPI service that performs document parsing, embeddings and FAISS retrieval for the RAG handbook application. This separates UI/API responsibilities from machine-learning processing.

### Deployment and containerization

A deployed application needs a supported runtime, dependencies, secure environment configuration, error monitoring and a suitable startup command. A container image packages the application and its dependencies into a reproducible environment. Docker is a common option, but it is not required to learn Node.js. It does not eliminate the need for network, data storage, secrets management or access-control configuration.

For the development project, commit the source and lockfile, install using npm ci, configure the environment, run tests and start with npm start. Avoid using nodemon as a production deployment strategy.

### Common mistakes from the course notes

| Mistake | Better approach |
| --- | --- |
| Treating Node.js as a framework or database | Node.js is a JavaScript runtime; Express is a framework |
| Treating every module as a global object | Import modules explicitly; they have their own scopes |
| Mixing CommonJS and ESM without configuration | Choose a module system and use matching extensions/import syntax |
| Calling an imported namespace as a function | Access its exported member |
| Reading a file before an asynchronous write finishes | Await the write or place the read in its completion callback |
| Blocking the event loop with heavy computation | Use workers or appropriate separate services when justified |
| Missing express.json() | Register body parsing before routes using JSON |
| Omitting next() in middleware | Either send a response or continue with next() |
| Using GET for updates/deletes | Use appropriate POST, PUT, PATCH or DELETE routes |
| Using array length for new IDs | Use an independent ID sequence or database-generated ID |
| Returning errors with a 200 status | Return an appropriate HTTP status |
| Building SQL from untrusted strings | Use parameterized queries or safely constructed Knex queries |
| Storing plaintext passwords or keys | Hash passwords; store secrets in protected configuration |
| Treating a decoded JWT as verified | Verify its signature and required claims |
| Treating CORS as authorization | Implement authentication and authorization separately |
| Treating a seed as a migration | Migrations change schema; seeds populate data |
| Committing node_modules or .env | Commit source, package files and sanitized configuration examples |

### Recommended learning order

1. JavaScript basics, modules, callbacks, promises and async/await.
2. Node.js runtime, command line, npm, package.json and project structure.
3. Built-in modules, filesystem, paths, events and streams.
4. Native HTTP servers and request-response concepts.
5. Express routing, status codes, JSON bodies, middleware and errors.
6. Implement a complete CRUD API.
7. PostgreSQL integration with pg or Knex, plus migrations and seeds.
8. Configuration, authorization and secure backend practices.
9. Automated API and integration tests.
10. Connect the API to a frontend and prepare it for deployment.

### Official references

- [Node.js documentation](https://nodejs.org/docs/latest/api/)
- [npm documentation](https://docs.npmjs.com/)
- [Express documentation](https://expressjs.com/)
- [Express error handling](https://expressjs.com/en/guide/error-handling/)
- [Express production security](https://expressjs.com/en/advanced/best-practice-security/)
- [Express deprecated packages](https://expressjs.com/2025/05/16/express-cleanup-legacy-packages.html)
- [node-postgres](https://node-postgres.com/)
- [Knex documentation](https://knexjs.org/)
- [Knex migrations and seeds](https://knexjs.org/guide/migrations)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

## Working with AI Assistants (ChatGPT, Claude and Other LLMs)

AI assistants such as ChatGPT, Claude, Gemini and Microsoft Copilot use Large Language Models (LLMs) to understand instructions, generate content, analyze information, assist with software development and perform other tasks. Depending on their capabilities, they can also work with documents, images, audio, external applications and databases.

Although different AI assistants offer different features, the fundamental principles behind using them effectively are largely the same.

An important distinction is that an **LLM is the underlying model**, whereas an **AI assistant is an application that uses one or more models**, potentially combined with external tools, memory, search capabilities and other services.

### Common AI Assistants and Models

| AI Assistant / Model Family | Developed By | Description |
| --- | --- | --- |
| **ChatGPT / **GPT** | OpenAI | General-purpose AI assistance, content generation, programming and analysis |
| **Claude** | Anthropic | AI assistance, document analysis, writing and software development |
| **Gemini** | Google | Multimodal AI assistance and integration with Google's ecosystem |
| **Microsoft Copilot** | Microsoft | AI assistance integrated into productivity and development tools |
| **Llama** | Meta | Open-weight model family that can be used to build customized AI applications |
| **Mistral** | Mistral AI | Language models for general-purpose and specialized applications |
| **Qwen** | Alibaba | Model family supporting language, coding and multimodal tasks |
| **DeepSeek** | DeepSeek | Model family supporting language generation, reasoning and programming |

Capabilities vary according to the model, application, subscription, configuration and available tools.

### How an LLM Works

A **Large Language Model** generates text by predicting tokens based on its training and the context supplied to it.

The following diagram illustrates a simplified text generation process:

```text
User Input / Prompt
        |
        v
    Tokenization
        |
        v
  Token Embeddings
        |
        v
 Transformer Layers
        |
        v
 Next Token Probabilities
        |
        v
    Token Selection
        |
        v
 Repeat Until Completion
        |
        v
   Generated Response
```

For example, given the following input:

```text
The capital of France is
```

The model might assign illustrative probabilities to possible next tokens:

| Possible Token | Probability |
| --- | ---: |
| Paris | 96% |
| Lyon | 2% |
| London | 1% |
| Other tokens | 1% |

The model selects a token according to its generation settings and repeats the process until the response is completed.

These probabilities are illustrative, rather than measurements taken from an actual model.

An LLM ***does not necessarily verify*** whether its generated information is factually correct. It can produce a convincing answer that contains incorrect information.

### Tokens and Context Windows

A **token** is a basic unit of text processed by an LLM. A token may represent an entire word, part of a word, punctuation or another character sequence.

Before processing text, a **tokenizer** splits the input into tokens and assigns each token a numerical ID.

For example, a tokenizer might represent the following word:

```text
Unbelievable
```

As:

```text
Un + believe + able
```

The actual tokenization depends on the tokenizer used by the model.

#### Token Estimation

A general rule of thumb for English text is:

- 1 token approximately equals 4 characters.
- 1 token approximately equals 0.75 words.
- 100 tokens approximately equal 75 words.

| Tokens | Approximate English Words |
| ---: | ---: |
| 100 | 75 |
| 500 | 375 |
| 1,000 | 750 |
| 10,000 | 7,500 |
| 100,000 | 75,000 |

These are approximate values. Programming code, numbers, emojis and non-English languages may require different numbers of tokens.

Tokens influence several aspects of an AI application:

- **Cost:** Some API providers charge according to token usage.
- **Performance:** Processing and generating more tokens generally requires more computational resources.
- **Context:** Models can process only a limited number of tokens at a time.
- **Response length:** Generation can be limited by the maximum output token setting.

#### Context Window

The **context window** is the maximum amount of information a model can consider during an interaction, measured in tokens.

Depending on the implementation, the context may include:

- System and application instructions.
- User prompts.
- Previous conversation messages.
- Uploaded documents.
- Retrieved information from external sources.
- Tool results.
- Generated responses.

A context window should not be confused with permanent memory. Information from previous conversations may need to be stored and retrieved by the application.

### Important LLM Terminology

#### Models and Training
Large Language Models (LLMs) learn patterns from massive text datasets and generate text by predicting the next token in a sequence. Training them happens in distinct stages, moving from broad language learning to following instructions and reasoning safely. 

| Term | Description |
| --- | --- |
| **Model** | A trained neural network designed to process information and perform tasks such as text generation |
| **Parameter** | A numerical weight within a neural network that is adjusted during training |
| **Pretraining** | The initial large-scale training process in which a model learns general patterns from training data |
| **Post-training** | Additional training that improves instruction following, usefulness, safety or specialized capabilities |
| **Fine-tuning** | Further training of an existing model using a targeted dataset |
| **RLHF** | Reinforcement Learning from Human Feedback; a technique for improving model behavior using human preferences |
| **Distillation** | Training a smaller model to reproduce some of the capabilities of a larger model |
| **Quantization** | Reducing the numerical precision of model parameters to decrease memory requirements and potentially improve performance |
| **Open-weight model** | A model whose trained weights are made available under a particular license |
| **Multimodal model** | A model capable of processing or generating multiple data types, such as text, images and audio |

An open-weight model is not necessarily fully open source. Its training data, source code or permitted uses may be restricted.

#### Text Processing and Generation
LLMs process text by breaking it into tokens, turning those tokens into numerical vectors, and predicting one token at a time using Transformer attention layers.

| Term | Description |
| --- | --- |
| **Token** | A basic unit of information processed by a language model |
| **Tokenizer** | A component that converts text into tokens and numerical IDs, and converts tokens back into text |
| **Prompt** | Instructions, questions, examples or other information supplied to a model |
| **Context Window** | The maximum amount of information a model can consider at one time |
| **Probability Distribution** | The probabilities assigned to possible next tokens |
| **Temperature** | A setting that influences the randomness of generated output |
| **Maximum Output Tokens** | A setting limiting the number of tokens that can be generated |
| **Hallucination** | Information generated by an AI that is incorrect, fabricated or unsupported by the available evidence |
| **Latency** | The delay between submitting a request and receiving a response |

#### Neural Network Architecture
Most LLMs run on Transformer neural networks that turn text into numbers, weigh word relationships using self-attention, and predict the next token in a sequence.

| Term | Description |
| --- | --- |
| **Transformer** | A neural network architecture that uses attention mechanisms to process relationships between tokens |
| **Attention** | A mechanism that determines the relevance of different parts of a sequence |
| **Self-attention** | An attention mechanism that examines relationships between tokens within the same sequence |
| **Multi-head Attention** | Multiple attention operations that allow a transformer to learn different relationships simultaneously |
| **Vector** | An ordered collection of numerical values used to represent information |
| **Embedding** | A numerical vector representing information such as text, images or documents |
| **Layer** | One processing stage within a neural network |
| **Feed-Forward Network (FFN)** | A neural network component that independently transforms each token's representation |

#### AI Applications and Integration
AI applications are software tools that use AI—like natural language processing (NLP), computer vision, machine learning, and generative models—to automate tasks or personalize experiences, while AI integration is the process of embedding those capabilities directly into existing apps, data stores, and workflows. 

| Term | Description |
| --- | --- |
| **RAG** | Retrieval-Augmented Generation; retrieving external information and supplying it to a model before generating a response |
| **Chunking** | Dividing large documents into smaller sections for processing, embedding or retrieval |
| **Tool Calling** | Allowing a model to request the execution of an external function, API or tool |
| **Agent** | An AI-based system capable of planning and performing actions to achieve an objective |
| **Subagent** | A specialized agent assigned part of a larger task |
| **Memory** | Mechanisms for storing and retrieving information across interactions |
| **Guardrail** | A constraint, filter or validation mechanism that controls AI inputs, outputs or actions |
| **MCP** | Model Context Protocol; an open standard for connecting AI applications to external tools and data sources |
| **SDK** | Software Development Kit; a collection of libraries, tools and documentation used to develop applications |
| **Artifact** | A separate deliverable generated by an AI assistant, such as a document, application or visualization |

### Understanding Transformers

**Transformers** are the underlying neural network architecture used by many modern LLMs.

A simplified transformer workflow is:

```text
Input Text
    |
    v
Tokenization
    |
    v
Token Embeddings + Positional Information
    |
    v
Multi-head Self-attention
    |
    v
Feed-Forward Neural Network
    |
    v
Additional Transformer Layers
    |
    v
Output Probabilities
```

#### Contextual Representations

The meaning of a word depends on the surrounding context.

For example:

```text
I deposited money at the bank.
```

```text
We sat on the bank of the river.
```

Although both sentences contain the word `bank`, its meaning differs.

Transformer layers use surrounding information to create context-aware representations of tokens.

#### Self-attention: Query, Key and Value

Self-attention uses three learned representations:

| Component | Description |
| --- | --- |
| **Query (Q)** | Represents what information a token is looking for |
| **Key (K)** | Represents information that other tokens can be matched against |
| **Value (V)** | Represents the information contributed by a token |

The attention mechanism compares queries with keys to determine how much information to incorporate from the corresponding values.

For example:

```text
David dropped the glass because it was slippery.
```

Attention can help the model associate the word `it` with the word `glass`.

In an autoregressive language model, attention is typically restricted so that a token cannot access future tokens during generation.

#### Multi-head Attention

Multi-head attention performs several attention operations in parallel. Different attention heads may learn to identify different relationships, including:

- Grammatical relationships.
- Entities and pronouns.
- Repeated patterns.
- Relationships between nearby tokens.
- Long-distance dependencies.
- Contextual meaning.

#### Feed-Forward Neural Networks (FFN)

After the attention operation, a transformer typically uses a feed-forward neural network to further process each token's representation.

The FFN applies learned mathematical transformations to its input and passes the results to subsequent processing stages.

### LLM Generation Settings

Some AI applications and APIs allow developers to modify the settings used during text generation.

| Setting | Description |
| --- | --- |
| **Temperature** | Influences how predictable or varied the selected tokens are |
| **Top-p** | Restricts token sampling to a group of tokens based on cumulative probability |
| **Max Tokens** | Limits the length of the generated response |

#### Temperature

Lower temperature values generally produce more predictable responses, while higher values generally produce more varied responses.

| Temperature | Typical Behavior |
| ---: | --- |
| 0.0 | More predictable output |
| 0.3 | Focused and relatively consistent |
| 0.7 | Balance between variety and consistency |
| 1.0 | Greater variety |
| Above 1.0 | Potentially more unpredictable, if supported |

For example:

- Use a lower temperature when extracting information from documents.
- Use a moderate temperature when generating explanations.
- Use a higher temperature when brainstorming creative ideas.

A low temperature does not guarantee factual accuracy or identical responses.

The supported settings and their behavior vary between models.

### Prompt Engineering

**Prompt Engineering** is the process of designing and refining instructions supplied to an AI model in order to obtain more useful, accurate and relevant results.

A well-designed prompt reduces ambiguity by explaining what the AI should do, what information it should use and how its response should be structured.

#### The Five-Step Prompt Framework

| Step | Description |
| --- | --- |
| 1. Role and Task | Define the role the AI should assume and the task it should perform |
| 2. Context | Provide relevant background information, objectives and audience details |
| 3. References and Constraints | Supply examples, source material, requirements and limitations |
| 4. Format | Specify the required structure of the response |
| 5. Evaluate and Iterate | Review the response and refine the prompt if necessary |

#### The Five Building Blocks of a Prompt

| Block | Question | Example |
| --- | --- | --- |
| **Role** | Who should the AI act as? | Act as a Senior QA Engineer. |
| **Task** | What should the AI do? | Create a test plan for a login page. |
| **Context** | What does the AI need to know? | Users can log in with an email address and password. |
| **Format** | How should the response be presented? | Create a Markdown table. |
| **Constraints** | What limitations should be followed? | Include positive, negative and boundary tests. |

#### Example: Basic Prompt

```text
Create tests for a login page.
```

Although this prompt may produce useful results, it does not provide enough information about the application, expected behavior or desired format.

#### Example: Structured Prompt

```text
Role:
Act as a Senior QA Engineer.

Task:
Create a functional test plan for a login page.

Context:
The application allows registered users to log in using
an email address and password.

Requirements:
- Email addresses must have a valid format.
- Passwords must contain at least 8 characters.
- Both fields are mandatory.

Format:
Create a Markdown table with the following columns:
- Test ID
- Test Description
- Test Steps
- Expected Result

Constraints:
- Include positive, negative and boundary tests.
- Do not invent additional application requirements.
- Mark missing requirements as TO CONFIRM.
```

The structured prompt gives the AI more information and defines clear expectations for the output.

### Common Causes of Poor AI Responses

| Cause | Typical Problem | Recommended Solution |
| --- | --- | --- |
| Missing Facts | The AI invents dates, names or requirements | Supply the relevant facts and source material |
| Missing Audience | The response uses an inappropriate tone or complexity | Specify who will read the response |
| Missing Format | The response is presented in an unsuitable structure | Specify a table, list, code block or other format |
| Missing Constraints | The response is too long, too vague or overly complicated | Define length, tone, scope and limitations |

Not every incorrect AI response is caused by a poorly written prompt. Model limitations, incorrect source information and retrieval failures can also affect the result.

### Reusable Prompt Templates

Prompt templates allow users to perform recurring tasks without rewriting all their instructions each time.

#### Example 1: Drafting an Email

```text
Act as [ROLE] writing an email to [AUDIENCE].

Draft an email concerning [SUBJECT].

Use the following facts:
- [FACT 1]
- [FACT 2]
- [FACT 3]

Required action:
[ACTION AND DEADLINE]

Format:
- Subject line
- Short introduction
- Relevant bullet points
- Closing statement

Constraints:
- Maximum [NUMBER] words.
- Use a [TONE] tone.
- Do not invent additional facts.
- Mark missing information as [TO CONFIRM].
```

#### Example 2: Rewriting Existing Content

```text
Act as a technical editor.

Rewrite the following text so it is easier to understand.

Requirements:
- Preserve the original meaning.
- Preserve all names, dates, figures and deadlines.
- Do not introduce new facts or commitments.
- Correct grammatical and spelling errors.
- Use plain English.

Original text:
"""
[INSERT ORIGINAL TEXT HERE]
"""

Output:
Return the rewritten text followed by a brief explanation
of the changes.
```

Triple quotation marks help distinguish source material from instructions. However, delimiters alone do not provide complete protection against prompt injection.

#### Example 3: Summarizing a Document

```text
Act as a document analyst.

Read the document below and answer the following questions:

1. What are the main points?
2. What actions are required?
3. Are there any deadlines?
4. What information is missing or unclear?

Requirements:
- Use only information contained in the document.
- Do not invent or assume missing information.
- Include supporting quotations or section references.
- If information is unavailable, write "Not covered".

Document:
"""
[INSERT DOCUMENT HERE]
"""
```

This prompting technique is particularly useful when developing RAG applications, where answers should be grounded in retrieved documents.

#### Example 4: Reviewing and Debugging Code

```text
Act as a Senior Python Developer and QA Engineer.

Review the following code and identify the cause of the error.

Environment:
- Python 3.13
- Windows
- Visual Studio Code

Expected behavior:
[DESCRIBE EXPECTED BEHAVIOR]

Actual behavior:
[DESCRIBE ACTUAL BEHAVIOR]

Error message:
[INSERT ERROR MESSAGE]

Code:
[INSERT CODE]

Requirements:
- Explain the root cause where it can be determined.
- Identify the affected lines of code.
- Suggest the smallest necessary correction.
- Preserve existing comments and unrelated functionality.
- Provide the corrected code.
- Explain how to test the correction.
- Do not claim that tests passed unless they were executed.
```

#### Example 5: Generating Documentation

```text
Act as a Technical Writer.

Create documentation for the supplied Python application.

Audience:
Developers with basic Python knowledge.

Include:
- Application overview
- Prerequisites
- Installation instructions
- Required dependencies
- Execution instructions
- Usage examples
- Known limitations

Format:
Markdown suitable for a GitHub README.md file.

Constraints:
- Use only features present in the supplied code.
- Do not invent completed functionality.
- Clearly identify planned features.
```

### Controlling Tone and Writing Style

Providing specific writing requirements is generally more effective than using vague descriptions.

| Vague Instruction | More Specific Instruction |
| --- | --- |
| Make it professional | Use neutral, factual language without unnecessary expressions |
| Make it friendlier | Use warm, conversational language while preserving the original facts |
| Make it firmer | State the requirements and deadline clearly without unnecessary qualifications |
| Make it softer | Begin with what can be done before explaining the limitations |
| Make it simpler | Use short sentences, avoid jargon and explain unfamiliar terms |
| Make it shorter | Reduce the text by approximately 50% without removing important information |
| Make it technical | Use appropriate terminology and include implementation details |
| Make it beginner-friendly | Assume basic knowledge and explain each step with an example |

### Evaluating and Refining AI Responses

A useful AI response may require several iterations.

Rather than rewriting the entire prompt, identify the specific problem and request a targeted correction.

| Problem | Suggested Follow-up Prompt |
| --- | --- |
| Response is too long | Reduce the length by half while preserving the important facts. |
| Response is too formal | Use more conversational language without changing the meaning. |
| Response is too vague | Replace general statements with specific information from the source. |
| Incorrect opening | Rewrite only the first paragraph. |
| Information was invented | Remove the unsupported information and mark it as TO CONFIRM. |
| Multiple possible approaches | Provide two alternative solutions and compare their advantages and disadvantages. |
| Code contains unnecessary changes | Modify only the affected function and preserve the remaining code. |
| Response is almost correct | Keep everything unchanged except for the following correction. |

A useful general principle is:

```text
Identify the problem
        |
        v
Request a specific correction
        |
        v
Preserve the correct information
        |
        v
Verify the updated response
```

### Validating AI-Generated Information

AI-generated information should not automatically be considered accurate simply because it is presented confidently.

#### Four-Step Verification Process

| Step | Description |
| --- | --- |
| 1. Scan | Identify important names, dates, figures and factual claims |
| 2. Trace | Determine whether the information was supplied by the user, retrieved from a source or generated by the AI |
| 3. Check | Verify important claims against reliable primary sources |
| 4. Qualify | Clearly identify information that could not be independently verified |

For software development, verification may include:

- Reading the official documentation.
- Inspecting the generated source code.
- Running the application.
- Executing unit and integration tests.
- Checking edge cases.
- Performing regression testing.
- Verifying dependencies and software versions.
- Reviewing security and privacy implications.

An AI-generated test report should not claim that a test passed unless the test was actually executed and its result verified.

### Different Ways of Using AI

AI assistants can be accessed through several different interfaces.

| Method | Description | Typical Use |
| --- | --- | --- |
| Chat Application | A conversational interface accessed through a website or application | Questions, explanations and brainstorming |
| Project Workspace | An environment containing related conversations, files and instructions | Long-term projects |
| IDE Integration | AI functionality integrated into a development environment | Programming, debugging and code review |
| CLI | A command-line interface for interacting with an AI assistant | Development and task automation |
| Browser Integration | AI assistance integrated into a web browser | Research and website-related tasks |
| API | Programmatic access to an AI model or service | Developing customized AI applications |
| SDK | Libraries and utilities for integrating AI functionality | Application and agent development |
| Local Model | A model executed on the user's own computer or server | Offline processing and experimentation |
| Agentic System | An AI system capable of performing multiple related actions | Automated workflows and complex tasks |

Examples of AI development tools include Claude Code, OpenAI Codex, GitHub Copilot and other AI-enabled development environments.

Local model execution tools include Ollama, llama.cpp and LM Studio.

### Using an AI Model Through an API

An API allows an application to communicate programmatically with an AI model.

Instead of manually entering a prompt into a chat interface, a developer can send instructions from a Python, JavaScript or TypeScript application.

A typical workflow is:

```text
User Interface
      |
      v
Application Backend
      |
      v
AI API Request
      |
      v
LLM Processes Prompt
      |
      v
AI API Response
      |
      v
Application Processes Response
      |
      v
Result Displayed to User
```

A simplified, provider-independent request might contain:

```json
{
    "model": "model-name",
    "messages": [
        {
            "role": "system",
            "content": "You are a software testing assistant."
        },
        {
            "role": "user",
            "content": "Generate three login test cases."
        }
    ],
    "temperature": 0.3,
    "max_tokens": 500
}
```

This is a conceptual example. Actual request formats, authentication requirements and supported parameters depend on the API provider.

### Roles in AI Conversations

Many AI APIs distinguish between different types of messages.

| Role | Description |
| --- | --- |
| **System** | General instructions defining the assistant's behavior |
| **Developer** | Application-level instructions and requirements, where supported |
| **User** | Questions, requests and information supplied by the user |
| **Assistant** | Responses generated by the AI |
| **Tool** | Information returned by an external tool or function |

For example:

```text
System:
You are a Python programming tutor.
Explain concepts using beginner-friendly examples.

User:
What is a Python dictionary?

Assistant:
A dictionary is a collection of key-value pairs...
```

Not every AI provider uses the same message roles or instruction hierarchy.

### Extending AI Capabilities

Modern AI applications can combine LLMs with external capabilities to perform tasks beyond basic text generation.

| Feature | Description |
| --- | --- |
| Skills | Reusable instructions or workflows designed for specific tasks |
| Connectors | Integrations providing access to external applications or data |
| Plugins | Extensions adding functionality to an AI application |
| Tool Calling | Requests to execute external functions or services |
| MCP | A standardized protocol for connecting external tools and data sources |
| Hooks | Operations triggered by specified events in an application or agent lifecycle |
| Subagents | Specialized AI agents assigned individual tasks |
| Memory | Information retained or retrieved across interactions |
| Guardrails | Validation and permission mechanisms restricting AI behavior |

Examples of external integrations include:

- GitHub
- Google Drive
- Slack
- Databases
- Web search engines
- File systems
- Email applications
- Calendar applications
- Testing frameworks

### Model Context Protocol (MCP)

The **Model Context Protocol (MCP)** is an open standard originally introduced by Anthropic that enables AI applications to connect to external tools and data sources using a common protocol.

Instead of implementing a completely different AI integration for every external service, developers can expose supported capabilities through MCP servers.

```text
                         AI Application
                               |
                           MCP Client
                               |
            +------------------+------------------+
            |                  |                  |
       MCP Server         MCP Server         MCP Server
            |                  |                  |
          GitHub            Database          File System
```

MCP can be used for tasks such as:

- Retrieving files from a GitHub repository.
- Searching an organization's documents.
- Executing permitted database queries.
- Accessing external application data.
- Running predefined tools.

MCP does not automatically grant unrestricted access to external systems. Appropriate authentication, authorization and tool permissions are still required.

### Agentic AI

An **AI agent** is a system that uses an AI model together with tools and application logic to work towards an objective.

Rather than generating a single response, an agent may perform several related operations.

A typical agent workflow is:

```text
Receive Objective
        |
        v
    Create Plan
        |
        v
    Select Tool
        |
        v
    Perform Action
        |
        v
    Review Result
        |
        v
Objective Completed? ---- No ----> Continue Processing
        |
       Yes
        |
        v
  Return Final Result
```

For example, an AI software testing agent might:

1. Inspect the application requirements.
2. Analyze the source code.
3. Generate test cases.
4. Execute the tests using an external testing tool.
5. Analyze failed tests.
6. Generate a test report.

The agent must have access to the relevant tools and permissions to perform these operations.

#### Subagents

**Subagents** are specialized agents responsible for individual parts of a larger task.

For example:

```text
Main Development Agent
        |
        +-- Requirements Analysis Agent
        |
        +-- Development Agent
        |
        +-- QA and Testing Agent
        |
        +-- Security Review Agent
        |
        +-- Documentation Agent
```

This approach separates responsibilities and can make complex workflows easier to manage. However, the results produced by the subagents still need to be integrated and verified.

### Hooks and Middleware

**Hooks** and **middleware** allow developers to execute additional functionality at specific stages of an application or workflow.

| Concept | Description |
| --- | --- |
| **Hook** | Functionality triggered by a defined event in a framework or application lifecycle |
| **Middleware** | Functionality executed as part of a processing chain between different operations |

#### AI Agent Hook Example

An AI coding agent could trigger the following workflow after modifying a Python file:

```text
AI Modifies File
       |
       v
Post-edit Hook
       |
       v
Run Code Formatter
       |
       v
Run Automated Tests
       |
       v
Return Test Results
```

For example, a hook could execute:

```bash
python -m pytest
```

This enables the application to automatically validate changes made by the AI.

The configuration and supported hook events depend on the AI development tool being used.

#### React Hooks Example

React provides hooks for managing component state and lifecycle-related behavior.

```jsx
import { useState, useEffect } from "react";

function Counter() {
    const [count, setCount] = useState(0);

    useEffect(() => {
        document.title = `Count: ${count}`;
    }, [count]);

    return (
        <button onClick={() => setCount(count + 1)}>
            {count}
        </button>
    );
}
```

- `useState()` maintains the counter value between renders.
- `useEffect()` synchronizes the browser tab title with the counter value.

React hooks are framework-specific and should ***not be confused with event-based hooks*** provided by AI agents.

#### Express Middleware Example

```javascript
app.use((req, res, next) => {
    console.log(req.method, req.path);
    next();
});

app.get("/movies", (req, res) => {
    res.json([
        "Amadeus",
        "Some Like It Hot"
    ]);
});
```

The middleware logs information about the incoming request before passing control to the next handler.

In an AI application, middleware could similarly be used to validate prompts, check authentication, monitor token usage or log API requests.

### Organizing AI-Assisted Development Projects

AI coding assistants can make use of project-specific instructions, configuration files and reusable workflows.

Depending on the AI development environment, these may include:

| File / Directory | Purpose |
| --- | --- |
| `AGENTS.md` | General project instructions for compatible AI coding agents |
| `CLAUDE.md` | Project instructions specifically intended for Claude Code |
| `SKILL.md` | Instructions describing how to perform a reusable task |
| `README.md` | General project documentation |
| `CONTRIBUTING.md` | Development and contribution guidelines |
| `.env` | Environment-specific configuration values |
| `.gitignore` | Files and directories excluded from version control |
| `docs/` | Project documentation |
| `tests/` | Automated tests |
| `skills/` | Reusable workflows |
| `agents/` | Specialized agent definitions |

The exact file names, directory locations and loading behavior depend on the AI development tool.

#### Example Project Structure

```text
my-project/
|
|-- AGENTS.md
|-- README.md
|-- CONTRIBUTING.md
|-- requirements.txt
|-- .env.example
|-- .gitignore
|
|-- src/
|   |-- app.py
|   |-- embeddings.py
|   |-- vector_store.py
|
|-- tests/
|   |-- test_app.py
|   |-- test_embeddings.py
|
|-- docs/
|   |-- architecture.md
|   |-- TEST_PLAN_AND_REPORT.md
|
|-- skills/
|   |-- code-review/
|   |   |-- SKILL.md
|   |
|   |-- testing/
|       |-- SKILL.md
|
|-- agents/
    |-- reviewer.md
    |-- documentation.md
```

This is an illustrative directory structure rather than a configuration standard supported automatically by every AI tool.

#### Example: AGENTS.md

```markdown
# Project Instructions

## Development Environment

- Use Python 3.13.
- Install dependencies from requirements.txt.
- Use a virtual environment.

## Coding Standards

- Use descriptive variable and function names.
- Preserve existing comments.
- Do not modify unrelated functionality.
- Follow PEP 8 guidelines.

## Testing

Run the following command before completing code changes:

python -m pytest

Do not report successful tests unless they have been executed.

## Documentation

- Update README.md when installation or execution
  instructions change.
- Document known limitations.
- Distinguish implemented features from planned features.

## Security

- Never commit API keys or passwords.
- Store sensitive configuration in environment variables.
- Request approval before performing destructive operations.
```

#### Example: SKILL.md

```markdown
# Code Review Skill

## Objective

Review Python source code for correctness,
maintainability and potential defects.

## Workflow

1. Identify the purpose of the code.
2. Review the application requirements.
3. Check for syntax and logical errors.
4. Identify potential security issues.
5. Suggest minimal corrections.
6. Identify appropriate regression tests.

## Output

- Summary
- Identified issues
- Recommended changes
- Suggested tests
- Known limitations
```

#### Best Practices for Project Instructions

- Keep instructions concise and specific.
- Document build and testing commands.
- Include information the AI cannot easily determine from the source code.
- Separate general project instructions from task-specific instructions.
- Store shared instructions in version control when appropriate.
- Keep personal settings and sensitive configuration out of version control.
- Update instructions when project requirements change.
- Verify that the AI development environment has loaded the intended instructions.

### AI-Generated Artifacts

Some AI applications can generate and manage deliverables separately from a conversational response.

These deliverables may include:

| Artifact | Example |
| --- | --- |
| **Documents** | Requirements, reports and user guides |
| **Spreadsheets** | Test reports, data analysis and schedules |
| **Presentations** | Project demonstrations and training materials |
| **Source Code** | Python, JavaScript and TypeScript applications |
| **Web Pages** | HTML, CSS and interactive applications |
| **Diagrams** | Architecture diagrams and process flows |
| **Whiteboards** | Brainstorming and project planning |
| **Task Lists** | Development tasks and testing checklists |
| **Visualizations** | Charts, graphs and dashboards |

Depending on the AI application, artifacts may be editable, downloadable, executable, privately hosted or shareable.

Generated artifacts should be reviewed before they are distributed or published.

### Using AI to Compare Files and Analyze Data

AI assistants can help compare documents, spreadsheets, JSON files, CSV files and other data sources.

A reliable comparison process consists of five stages.

| Stage | Description |
| --- | --- |
| **Frame** | Define what should be compared and what constitutes a difference |
| **Normalize** | Convert data into consistent formats |
| **Match** | Match corresponding records using a common identifier |
| **Classify** | Identify added, removed, changed and unchanged records |
| **Summarize** | Report differences and highlight significant findings |

#### Common Data Normalization Problems

| Problem | Example | Solution |
| --- | --- | --- |
| Date Formats | `14/04/2026` and `2026-04-14` | Use a consistent date format such as ISO 8601 |
| Number Formats | `1,000.50` and `1000.50` | Standardize decimal and thousands separators |
| Name Variations | `Bob Smith` and `Robert Smith` | Establish a verified mapping or matching rule |
| Reference Formatting | `EMP-001` and `EMP001` | Normalize formatting where appropriate |
| Hidden Characters | Leading spaces, trailing spaces or hidden characters | Clean strings before comparison |
| Granularity Differences | One record representing several records in another file | Establish the correct level of comparison |

#### Example Prompt: Comparing Two Files

```text
Act as a Data Analyst and QA Engineer.

Compare the two supplied CSV files.

Use employee_id as the unique record identifier.

Before comparison:
- Remove unnecessary leading and trailing spaces.
- Normalize dates to YYYY-MM-DD.
- Normalize numerical formats.

Classify each record as:
- Added
- Removed
- Changed
- Unchanged

Return:
1. A summary of the total number of records.
2. A table containing all identified differences.
3. A list of records that could not be matched.
4. Any assumptions made during the comparison.

Do not silently modify the original files.
```

For large datasets or exact comparisons, it is generally better to use conventional programming tools such as Python, pandas or SQL to perform the comparison and use the AI to assist with writing the code or explaining the results.

### Responsible and Ethical Use of AI

AI assistants are tools designed to assist humans. They should not automatically replace human judgment, responsibility or accountability.

#### Data Privacy and Confidentiality

Before providing information to an AI service:

- Check your organization's AI usage policy.
- Use approved AI tools for confidential work.
- Avoid supplying passwords, API keys and authentication tokens.
- Remove unnecessary personal information.
- Avoid uploading confidential customer or employee information.
- Understand the application's data retention and sharing policies.
- Verify permissions before granting access to external applications.

Sensitive information can sometimes be replaced with placeholders.

| Original Information | Placeholder |
| --- | --- |
| Employee name | `[EMPLOYEE]` |
| Customer name | `[CUSTOMER]` |
| Salary | `[AMOUNT]` |
| Home address | `[ADDRESS]` |
| Medical information | `[MEDICAL_DETAILS]` |
| Identification number | `[ID_NUMBER]` |
| API key | `[API_KEY]` |

Only provide the information necessary to complete the task.

#### Human Accountability

Certain decisions require appropriate human judgment and, where necessary, qualified professional oversight.

Examples include:

- Medical decisions.
- Legal filings.
- Financial commitments.
- Hiring and termination decisions.
- Security-sensitive operations.
- Production deployments.
- Signing contracts and official documents.

AI can assist with preparation, research and analysis, but an authorized human remains responsible for the final decision.

#### Common AI Risks

| Risk | Description | Possible Mitigation |
| --- | --- | --- |
| Hallucination | Generation of false or unsupported information | Verify important facts against reliable sources |
| Bias | Unfair or unbalanced results | Review the output and evaluate relevant perspectives |
| Privacy Exposure | Sensitive information is shared unintentionally | Anonymize data and use approved tools |
| Prompt Injection | Untrusted content attempts to manipulate AI instructions | Separate instructions from data and enforce tool permissions |
| Overreliance | Users accept AI responses without sufficient review | Require human validation |
| Insecure Code | Generated code contains security vulnerabilities | Perform code reviews and security testing |
| Unintended Actions | AI agents execute inappropriate or unauthorized operations | Apply permissions and approval mechanisms |
| Excessive Resource Usage | Unnecessary processing increases latency or cost | Manage context, token usage and model selection |

#### Final Checks Before Using AI-Generated Content

Before submitting, publishing or distributing AI-generated material:

1. Verify important names, dates, facts and figures.
2. Ensure the response satisfies the original requirements.
3. Confirm that confidential information is not included.
4. Check that the wording accurately represents your intentions.
5. Verify that code and technical instructions work as expected.
6. Identify assumptions and unverified claims.
7. Disclose significant AI involvement when appropriate or required.
8. Ensure that you understand and accept responsibility for the final result.

### AI-Assisted Software Development

AI assistants can support most stages of the Software Development Life Cycle (SDLC).

| Stage | Possible AI Assistance |
| --- | --- |
| Requirements Analysis | Identifying ambiguities and missing requirements |
| Architecture | Suggesting system designs and technology choices |
| Development | Generating, explaining and refactoring code |
| Debugging | Analyzing exceptions and identifying possible root causes |
| API Testing | Creating requests, test data and validation scenarios |
| Security | Identifying potentially insecure code and configurations |
| Documentation | Creating README files, technical guides and release notes |
| Maintenance | Reviewing existing code and suggesting improvements |
| Reporting | Summarizing test results and known limitations |

AI can significantly reduce the time required to prepare test plans, generate test data, develop automation scripts and document defects.

### Summary

AI assistants combine Large Language Models with capabilities such as external tools, document retrieval, memory and application integrations.

Effective use of AI requires an understanding of:

- Tokens and context windows.
- Transformer architecture.
- Prompt engineering.
- Model generation settings.
- APIs and SDKs.
- Tool calling and MCP.
- RAG and external data retrieval.
- Agentic AI and reusable workflows.
- Output validation.
- Data privacy and responsible AI usage.

The specific AI assistant being used is often less important than understanding how to communicate requirements, provide appropriate context, evaluate results and integrate AI capabilities into existing development and business workflows.

**AI should be treated as a powerful assistant, not as an unquestionable source of truth.**

## Large Language Models (LLMs) and Generative AI (GenAI)

**Generative AI (GenAI)** is a branch of artificial intelligence that creates new content based on patterns learned during training. It can generate text, source code, images, audio, video and other forms of data.

A **Large Language Model (LLM)** is a neural network trained on large quantities of data to process language and perform tasks such as answering questions, classifying information, summarizing documents and generating text or code.

Not all generative AI models are LLMs, and not all language models are designed primarily for text generation.

| Term | Description | Example |
| --- | --- | --- |
| **Artificial Intelligence (AI)** | The broad field of systems performing tasks associated with human intelligence | Recommendation system |
| **Machine Learning (ML)** | Learning patterns from data rather than explicitly programming every rule | Spam classifier |
| **Deep Learning (DL)** | Machine learning using neural networks with multiple layers | Image recognition |
| **Natural Language Processing (NLP)** | Processing, understanding and generating human language | Sentiment analysis |
| **Generative AI (GenAI)** | Creating new content from learned patterns | Image or text generator |
| **Large Language Model (LLM)** | A large neural language model | GPT, Llama, Qwen |

Generative AI is not limited to conversational applications such as ChatGPT or Claude. Developers can incorporate pretrained models into their own applications using local inference, libraries or external APIs.

### Natural Language Processing (NLP)

Natural Language Processing is the field of artificial intelligence concerned with processing human language.

Traditional NLP often relies on linguistic rules, statistical models and manually engineered features. Modern NLP increasingly uses neural networks and pretrained transformer models.

| Term | Description | Example |
| --- | --- | --- |
| **Syntax** | Grammatical structure of a sentence | Subject, verb and object |
| **Semantics** | Meaning of a word or sentence | Bank can mean a financial institution or riverbank |
| **Parsing** | Analyzing grammatical structure | Identifying the subject of a sentence |
| **Tokenization** | Splitting text into words, subwords, characters or punctuation | "The cat sat" becomes three word tokens |
| **Stemming** | Removing word endings using rules | studying → studi |
| **Lemmatization** | Reducing a word to its dictionary form | became → become |
| **Lowercasing** | Converting letters to lowercase | President → president |
| **POS Tagging** | Identifying the grammatical role of words (Part of Speech) | book as a noun or verb |
| **Named Entity Recognition (NER)** | Identifying named people, places, organizations and other entities | Paris → location |
| **Relationship Extraction** | Identifying relationships between entities | Company A employs Person B |
| **Lexicon** | A dictionary containing linguistic information | Mapping excellent to positive sentiment |
| **Stop Words** | Common words sometimes removed during traditional text processing | the, a, of |

Stemming, lemmatization and stop-word removal are optional techniques used in certain NLP pipelines. They should not automatically be applied before transformer tokenization, because they may remove useful context.

#### Example: Tokenization, Stemming and Lemmatization with NLTK

Install the Natural Language Toolkit:

```bash
python -m pip install nltk
```

```python
import nltk
from nltk.tokenize import wordpunct_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download("wordnet")

text = "The students are studying."
tokens = wordpunct_tokenize(text)

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

print(tokens)
print(stemmer.stem("studying"))        # studi
print(lemmatizer.lemmatize("studying", pos="v"))  # study
```

The stemmer applies rules to remove endings. The lemmatizer uses linguistic information to return a dictionary form.

### Traditional NLP and Feature Engineering

Feature engineering converts raw text into numerical representations that traditional machine learning algorithms can process.

| Technique | Description |
| --- | --- |
| **Bag of Words (BoW)** | Counts occurrences of words without preserving their order |
| **TF-IDF** | Gives greater weight to terms that are important in a document but less common across the document collection |
| **N-grams** | Represents consecutive sequences of words or characters |
| **POS Features** | Uses grammatical information about words |
| **Lexicon-based Features** | Uses predefined information such as positive and negative sentiment scores |

For example, Bag of Words may give "Dog bites man" and "Man bites dog" identical representations, even though their meanings differ.

#### Example: Bag of Words and TF-IDF

```bash
python -m pip install scikit-learn
```

```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

documents = [
    "The cat sat on the mat",
    "The dog sat on the sofa",
    "The cat likes milk"
]

# Count word occurrences.
bow = CountVectorizer()
counts = bow.fit_transform(documents)

print(bow.get_feature_names_out())
print(counts.toarray())

# Calculate term importance.
tfidf = TfidfVectorizer()
weights = tfidf.fit_transform(documents)

print(weights.toarray())
```

These numerical features can be supplied to classifiers such as Naive Bayes, Logistic Regression and Support Vector Machines (SVMs).

Traditional methods can be fast, inexpensive and effective for narrow tasks, but often struggle with ambiguity, unseen expressions and long-range context.

### Markov Chains and N-gram Language Models

A **Markov chain** is a mathematical model in which the next state depends on the current state rather than the full history of previous states.

In a simple text generator, a word can represent a state and the probabilities of following words can represent transitions.

| Term | Description |
| --- | --- |
| **State** | The current condition or word in the model |
| **Transition** | A move from one state to another |
| **Transition Probability** | The likelihood of a particular transition |
| **Transition Matrix** | A table of probabilities between states |
| **Markov Property** | The next state depends only on the current state |

An n-gram is a sequence of n consecutive tokens.

| N-gram | Example | Context used for prediction |
| --- | --- | --- |
| **Unigram** | cat | No preceding token |
| **Bigram** | cat sat | One preceding token |
| **Trigram** | the cat sat | Two preceding tokens |
| **Four-gram** | the cat sat down | Three preceding tokens |

Larger n-grams capture more local context but require more training data to reliably estimate probabilities.

#### Example: Markov Chain Text Generation

```python
import random
from collections import defaultdict

text = "the cat sat on the mat the cat drank milk"
words = text.split()

# Store the possible words that follow each word.
transitions = defaultdict(list)

for current, following in zip(words, words[1:]):
    transitions[current].append(following)

current = "the"
result = [current]

# Generate up to 12 additional words.
for _ in range(12):
    options = transitions.get(current)

    if not options:
        break

    current = random.choice(options)
    result.append(current)

print(" ".join(result))
```

Repeated transitions occur more often in the list and are therefore more likely to be selected.

This illustrates probabilistic generation but does not provide the contextual understanding of a modern neural language model.

### Rule-Based Chatbots

A rule-based chatbot selects responses according to predefined conditions or keyword matching. It does not need training data or a generative model.

```python
def chatbot(message):
    words = message.lower().split()

    if "hello" in words or "hi" in words:
        return "Hello! How can I help you?"
    elif "hours" in words:
        return "We are open from 9 AM to 5 PM."
    elif "bye" in words:
        return "Goodbye!"

    return "Information not available."

while True:
    message = input("You: ")

    if message.lower() == "exit":
        break

    print("Bot:", chatbot(message))
```

| Approach | Strengths | Limitations |
| --- | --- | --- |
| **Rule-based chatbot** | Predictable and inexpensive | Requires manual rules and cannot generalize well |
| **Markov chain** | Learns simple transition patterns | Limited context and poor long-form coherence |
| **Traditional ML classifier** | Fast for specific classification tasks | Requires features and labeled examples |
| **Transformer-based model** | Contextual representations and flexible tasks | Greater computational requirements and possible hallucinations |

### From Traditional NLP to Modern Language Models

Modern neural language models learn numerical representations and relevant features during training rather than depending entirely on manually engineered features.

| Approach | Description |
| --- | --- |
| **Feature Engineering** | Manually selecting useful characteristics of input data |
| **Representation Learning** | Allowing a neural network to learn useful representations |
| **Transfer Learning** | Reusing knowledge learned by a pretrained model for a different task |
| **Pretraining** | Training a model on a broad initial objective using large datasets |
| **Fine-tuning** | Adapting a pretrained model to a specific task |
| **Inference** | Using a trained model to generate predictions or outputs |

### Tokens, Tensors and Embeddings

An LLM cannot directly process human-readable words. A tokenizer converts text into numerical token IDs, and embedding layers convert those IDs into vectors that the model can process.

```text
Raw Text
   ↓
Tokenizer
   ↓
Token IDs
   ↓
Embedding Layer
   ↓
Vectors / Tensors
   ↓
Neural Network
```

| Term | Description |
| --- | --- |
| **Token** | A unit of text defined by a model's tokenizer |
| **Token ID** | A numerical identifier for a token in the vocabulary |
| **Vector** | An ordered collection of numbers |
| **Tensor** | A multidimensional numerical array |
| **Embedding** | A learned numerical representation of information |
| **Vocabulary** | The set of tokens available to a tokenizer |
| **Attention Mask** | Indicates which input positions should be considered, often excluding padding |
| **Padding** | Adds special tokens to make sequences the same length within a batch |
| **Truncation** | Shortens sequences that exceed a specified maximum length |

Static word embeddings may use one vector for each word, while contextual representations can vary according to the surrounding words. For example, the representation of bank differs in "river bank" and "bank account."

#### Example: PyTorch Tensors

```bash
python -m pip install torch
```

```python
import torch

vector = torch.tensor([1.0, 2.0, 3.0])
matrix = torch.tensor([[1, 2], [3, 4]])

print(vector.shape)   # torch.Size([3])
print(matrix.shape)   # torch.Size([2, 2])
print(vector.sum())   # tensor(6.)
```

#### Example: Tokenization with a Pretrained Tokenizer

```bash
python -m pip install torch transformers
```

```python
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

text = "I enjoyed watching the movie."
tokens = tokenizer.tokenize(text)
inputs = tokenizer(text, return_tensors="pt")

print(tokens)
print(inputs["input_ids"])
print(inputs["attention_mask"])
```

The tokenizer and model must be compatible. The first execution normally downloads the required files if they are not already cached.

### Transformer Architecture

Transformers use attention mechanisms to model relationships between tokens. Unlike recurrent neural networks (RNNs), which process a sequence through recurrent states, transformers can process available input positions in parallel during training.

Autoregressive generation still produces new tokens sequentially.

```text
Input Tokens
    ↓
Token Embeddings + Positional Information
    ↓
Multi-head Attention
    ↓
Residual Connection / Normalization
    ↓
Feed-Forward Network
    ↓
Residual Connection / Normalization
    ↓
Additional Transformer Layers
    ↓
Task-specific Output
```

The exact arrangement varies by architecture.

| Component | Description |
| --- | --- |
| **Positional Information** | Represents token order or relative positions |
| **Self-attention** | Lets tokens combine information from other permitted positions |
| **Multi-head Attention** | Performs multiple attention operations in parallel |
| **Feed-Forward Network (FFN)** | Transforms each token's representation independently |
| **Residual Connection** | Passes information around a transformation, supporting gradient flow |
| **Layer Normalization** | Normalizes activations to help stabilize training |
| **Encoder** | Produces representations of the input sequence |
| **Decoder** | Produces output representations or generates tokens |

#### Self-attention: Query, Key and Value

| Term | Description |
| --- | --- |
| **Query (Q)** | Represents the information a token is seeking |
| **Key (K)** | Represents information against which queries are compared |
| **Value (V)** | Represents the information to be combined using attention weights |
| **Softmax** | Converts attention scores into normalized weights |
| **Scaling** | Prevents large dot products from making softmax excessively sharp |

Scaled dot-product attention:

$$
Attention(Q,K,V)=softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

Here, d_k is the dimensionality of the key vectors.

#### Example: Simplified Self-attention Using PyTorch

```python
import math
import torch

# Three tokens, each represented by a two-dimensional vector.
Q = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
K = Q.clone()
V = torch.tensor([[2.0, 1.0], [1.0, 3.0], [4.0, 2.0]])

scores = Q @ K.T / math.sqrt(K.shape[-1])
weights = torch.softmax(scores, dim=-1)
output = weights @ V

print("Attention weights:", weights)
print("Contextual representations:", output)
```

This is a small mathematical demonstration, not a trained transformer. In an actual model, Q, K and V are calculated using learned projections. Decoder-only models also use causal masking so that tokens cannot attend to future positions.

Multi-head attention allows different heads to capture complementary relationships, such as grammar, entities, repeated patterns and dependencies between distant tokens.

### Types of Transformer Models

| Architecture | Examples | Main Strength | Typical Tasks |
| --- | --- | --- | --- |
| **Encoder-only** | BERT, RoBERTa, XLM-RoBERTa | Contextual text representations | Classification, NER, retrieval |
| **Decoder-only** | GPT, Llama, Qwen | Autoregressive generation | Chat, code, creative writing |
| **Encoder-decoder** | T5, BART, mT5 | Transforming input into output | Translation, summarization, paraphrasing |

An encoder-only model is not generally designed to produce free-form answers token by token like a chatbot.

#### Pretraining Objectives

| Objective | Description | Example |
| --- | --- | --- |
| **Masked Language Modeling (MLM)** | Predict missing tokens using surrounding context | BERT |
| **Causal Language Modeling (CLM)** | Predict the next token using preceding tokens | GPT-style models |
| **Next Sentence Prediction (NSP)** | Predict whether one sentence follows another in the original text | Original BERT |
| **Replaced Token Detection** | Identify tokens replaced by a generator | ELECTRA |
| **Denoising / Span Corruption** | Reconstruct text after parts of the input are corrupted or removed | BART, T5 |

### BERT (Bidirectional Encoder Representations from Transformers)

BERT is an encoder-only transformer designed to learn contextual representations using information on both sides of a token. The original BERT was pretrained using masked language modeling and next sentence prediction.

| Version | Layers | Hidden Size | Attention Heads | Approximate Parameters |
| --- | ---: | ---: | ---: | ---: |
| **BERT Base** | 12 | 768 | 12 | 110 million |
| **BERT Large** | 24 | 1024 | 16 | 340 million |

#### Common BERT Special Tokens

| Token | Description |
| --- | --- |
| **`[CLS]`** | Special classification token placed at the beginning of the sequence |
| **`[SEP]`** | Separates or terminates sequences |
| **`[MASK]`** | Represents a masked position during masked language modeling |
| **`[PAD]`** | Padding token |
| **`[UNK]`** | Unknown token |

#### Example: BERT Fill-in-the-Blank

```python
from transformers import pipeline

fill_mask = pipeline("fill-mask", model="bert-base-uncased")

results = fill_mask("The capital of France is [MASK].")

for result in results:
    print(result["token_str"], result["score"])
```

The model predicts likely missing tokens. Its scores do not guarantee that a prediction is factually correct.

#### BERT Variations

| Model | Description |
| --- | --- |
| **RoBERTa** | Revises BERT's pretraining approach and removes NSP from its training recipe |
| **DistilBERT** | A smaller model trained using knowledge distillation |
| **ALBERT** | Reduces parameter count through techniques including cross-layer parameter sharing |
| **ELECTRA** | Uses replaced token detection during pretraining |
| **mBERT** | Multilingual BERT trained across multiple languages |
| **XLM-RoBERTa** | Multilingual encoder based on the RoBERTa approach |
| **Sentence-BERT (SBERT)** | Adapts transformer representations for sentence similarity and retrieval |

#### Example: Sentiment Analysis

```python
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english"
)

reviews = [
    "I loved this movie!",
    "This movie was terrible."
]

for review, result in zip(reviews, classifier(reviews)):
    print(review, result["label"], result["score"])
```

Sentiment classification is an NLP task, not free-form generative AI. The model predicts a label and a score.

#### Example: Named Entity Recognition

```python
from transformers import pipeline

ner = pipeline(
    "ner",
    model="dslim/bert-base-NER",
    aggregation_strategy="simple"
)

print(ner("Alice works at Microsoft in London."))
```

NER can identify entities such as people, organizations and locations.

### Embeddings and Semantic Similarity

Sentence embedding models convert text into vectors designed to support similarity comparisons. Semantically similar text can have nearby representations even when it uses different words.

```bash
python -m pip install sentence-transformers
```

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Employees receive annual leave.",
    "Staff are entitled to vacation days.",
    "The server restarted yesterday."
]

embeddings = model.encode(sentences, normalize_embeddings=True)

# Dot product equals cosine similarity for normalized vectors.
scores = embeddings @ embeddings.T

print(embeddings.shape)
print(scores)
```

Standard BERT hidden states can be pooled into vectors, but a model trained specifically for sentence embeddings is often preferable for semantic retrieval.

#### Relationship to Retrieval-Augmented Generation (RAG)

```text
Documents → Chunking → Embedding Model → Vector Index
                                            ↑
Question → Embedding Model → Similarity Search
                                            ↓
                              Retrieve Relevant Chunks
                                            ↓
                              Prompt + Retrieved Context
                                            ↓
                                  Generative LLM
                                            ↓
                                      Answer
```

In the Week 9 handbook hackathon, a sentence-transformer model can encode handbook chunks and employee questions, while FAISS retrieves similar chunks. A separate generative model can formulate an answer from those chunks, if generation is implemented. Retrieving or extracting text alone is not generative inference.

### Text Generation and Softmax Temperature

Decoder-only language models produce logits (unnormalized scores) for possible next tokens. A softmax operation can convert these scores into probabilities, and a decoding strategy selects one or more candidate tokens.

$$
P_i=\frac{e^{z_i/T}}{\sum_j e^{z_j/T}}
$$

T is the temperature and must be positive in this formula.

| Setting | Description |
| --- | --- |
| **Low Temperature** | Sharpens probabilities toward higher-scoring tokens |
| **Temperature = 1** | Uses the unmodified softmax distribution |
| **High Temperature** | Flattens probabilities and increases variety during sampling |
| **Greedy Decoding** | Selects the highest-scoring next token |
| **Top-k Sampling** | Samples from the k highest-scoring candidates |
| **Top-p Sampling** | Samples from a candidate set whose cumulative probability reaches p |
| **Max New Tokens** | Limits the number of newly generated tokens |

```python
import torch

logits = torch.tensor([3.0, 2.0, 1.0])

for temperature in [0.3, 1.0, 2.0]:
    print(temperature, torch.softmax(logits / temperature, dim=0))
```

Low temperature may improve consistency but does not guarantee factual correctness. Temperature 0 is commonly implemented as a separate greedy mode rather than dividing logits by zero.

#### Example: Text Generation

```python
from transformers import pipeline

generator = pipeline("text-generation", model="distilgpt2")

result = generator(
    "Once upon a time,",
    max_new_tokens=30,
    do_sample=True,
    temperature=0.8,
    top_p=0.9,
    pad_token_id=generator.tokenizer.eos_token_id
)

print(result[0]["generated_text"])
```

DistilGPT2 is a small educational completion model, not an instruction-tuned assistant. It can generate incoherent or incorrect content.

### Pretraining, Fine-tuning and Inference

| Stage | Description |
| --- | --- |
| **Pretraining** | Learns broad patterns from large quantities of training data |
| **Fine-tuning** | Updates a pretrained model to improve performance for a specialized task or domain |
| **Post-training** | Additional adaptation such as instruction tuning or preference optimization |
| **Inference** | Uses learned model parameters to produce predictions |
| **Evaluation** | Measures performance on data not used to fit or select the model |

Fine-tuning is not required every time an LLM is used. Prompt engineering or RAG is often more appropriate when the objective is to use new instructions or current documents without retraining weights.

### Model Training Terminology

| Term | Description |
| --- | --- |
| **Dataset** | A collection of examples used for training or evaluation |
| **Label** | Expected answer or class associated with an example |
| **Training Set** | Data used to update model parameters |
| **Validation Set** | Data used to monitor performance and select settings |
| **Test Set** | Separate data reserved for final performance evaluation |
| **Batch** | A group of examples processed together |
| **Batch Size** | Number of examples in each batch |
| **Epoch** | One complete pass through the training set |
| **Forward Pass** | Calculates model predictions and, when labels are supplied, loss |
| **Loss** | A numerical measure of prediction error |
| **Gradient** | Indicates how a parameter change affects the loss |
| **Backpropagation** | Computes gradients through the network |
| **Optimizer** | Uses gradients to update model parameters |
| **AdamW** | Adaptive optimizer with decoupled weight decay |
| **Learning Rate** | Controls the size of parameter updates |
| **Weight Decay** | Regularization that discourages excessively large weights |
| **Overfitting** | Learning training examples too closely and performing poorly on new data |
| **Underfitting** | Failing to learn enough useful patterns |
| **Random Seed** | Controls random number generation to improve reproducibility |
| **Checkpoint** | Saved training state or model weights |

Setting seeds improves reproducibility but does not guarantee identical results across different hardware or software environments.

#### Fine-tuning Workflow

```text
Load Dataset
    ↓
Create Training / Validation / Test Splits
    ↓
Load Pretrained Model and Tokenizer
    ↓
Tokenize Dataset
    ↓
Create Batches
    ↓
Train Model
    ↓
Evaluate on Validation Data
    ↓
Select Model and Evaluate on Test Data
    ↓
Save Model and Tokenizer
    ↓
Use Model for Inference
```

#### Example: Fine-tuning a Transformer on IMDb Reviews

The IMDb dataset contains labeled positive and negative movie reviews. The following example uses a small subset to demonstrate the training process on modest hardware. A full training run requires more time and resources.

```bash
python -m pip install torch transformers datasets accelerate scikit-learn
```

```python
import numpy as np
from datasets import load_dataset
from sklearn.metrics import accuracy_score, f1_score
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    set_seed
)

set_seed(555)

model_name = "distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)

raw = load_dataset("stanfordnlp/imdb")

# Use small subsets for a learning exercise.
# Keep test examples separate from training and validation.
subset = raw["train"].shuffle(seed=555).select(range(1000))
split = subset.train_test_split(test_size=0.2, seed=555)
test = raw["test"].shuffle(seed=555).select(range(200))

def tokenize(batch):
    return tokenizer(batch["text"], truncation=True, max_length=128)

train = split["train"].map(tokenize, batched=True)
validation = split["test"].map(tokenize, batched=True)
test = test.map(tokenize, batched=True)

model = AutoModelForSequenceClassification.from_pretrained(
    model_name,
    num_labels=2,
    id2label={0: "NEGATIVE", 1: "POSITIVE"},
    label2id={"NEGATIVE": 0, "POSITIVE": 1}
)

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    return {
        "accuracy": accuracy_score(labels, predictions),
        "f1": f1_score(labels, predictions)
    }

args = TrainingArguments(
    output_dir="./imdb_results",
    num_train_epochs=1,
    learning_rate=2e-5,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    weight_decay=0.01,
    report_to="none",
    seed=555
)

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train,
    eval_dataset=validation,
    processing_class=tokenizer,
    compute_metrics=compute_metrics
)

trainer.train()
print("Validation:", trainer.evaluate())
print("Test:", trainer.evaluate(test))

trainer.save_model("./imdb_model")
tokenizer.save_pretrained("./imdb_model")
```

The first training run may display a warning that the classification head is newly initialized. This is expected when adapting a base model to a classification task.

This example uses a single epoch and abbreviated data for learning; it is not a production-quality benchmark. Hugging Face APIs can differ across installed versions.

#### Example: Using the Saved Classifier

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis", model="./imdb_model")

while True:
    review = input("Enter a movie review (or exit): ")

    if review.lower() == "exit":
        break

    if not review.strip():
        continue

    print(classifier(review, truncation=True, max_length=128))
```

#### Understanding the PyTorch Training Loop

The Hugging Face Trainer manages many training operations automatically. A manual training loop makes the underlying process clearer:

```python
# Assumes model, train_loader, optimizer and device are configured.
model.to(device)
model.train()

for batch in train_loader:
    batch = {key: value.to(device) for key, value in batch.items()}

    optimizer.zero_grad()      # Clear gradients from the previous batch.
    outputs = model(**batch)  # Forward pass.
    loss = outputs.loss       # Calculate prediction error.
    loss.backward()           # Backpropagation.
    optimizer.step()          # Update model weights.
```

During evaluation, use model.eval() and torch.inference_mode() (or torch.no_grad()) to disable training-specific behavior and gradient calculations.

### Parameter-Efficient Fine-Tuning (PEFT)

Full fine-tuning updates all model weights and can require substantial memory. PEFT techniques adapt a model by training only a small subset of parameters or added components.

| Method | Description |
| --- | --- |
| **Full Fine-tuning** | Updates all model parameters |
| **LoRA (Low-Rank Adaptation)** | Freezes base weights and learns low-rank updates to selected weight matrices |
| **QLoRA** | Uses LoRA-style adaptation with a quantized base model to reduce memory requirements |
| **Adapters** | Insert small trainable modules into an otherwise frozen model |
| **Prompt Tuning** | Learns continuous prompt embeddings |
| **Prefix Tuning** | Learns prefix representations used within attention layers |

#### How LoRA Works

LoRA represents an adjustment to a weight matrix as the product of two smaller matrices.

$$
W'=W+\frac{\alpha}{r}BA
$$

| Term | Description |
| --- | --- |
| **W** | Frozen pretrained weight matrix |
| **A and B** | Small trainable matrices |
| **r** | Rank, controlling the size of the adaptation |
| **Alpha** | Scaling factor for the learned update |
| **Adapter** | Saved learned parameters used alongside the base model |

Advantages include fewer trainable parameters, smaller task-specific checkpoints and lower training-memory requirements. The base model is still needed for normal adapter inference unless the compatible adapter is merged into it.

#### Example: Configuring LoRA for BERT Classification

```bash
python -m pip install torch transformers peft
```

```python
from transformers import AutoModelForSequenceClassification
from peft import LoraConfig, TaskType, get_peft_model

base_model = AutoModelForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels=2
)

config = LoraConfig(
    task_type=TaskType.SEQ_CLS,
    r=8,
    lora_alpha=16,
    lora_dropout=0.1,
    target_modules=["query", "value"]
)

model = get_peft_model(base_model, config)
model.print_trainable_parameters()
```

This configures the model for PEFT; it does not train the adapter. Target module names must match the selected model architecture.

### Vision Transformers (ViT)

A Vision Transformer applies transformer-style processing to images. Instead of splitting sentences into tokens, a ViT divides images into patches and transforms those patches into embeddings.

```text
Input Image
    ↓
Split Image into Patches
    ↓
Patch Embeddings + Positional Information
    ↓
Transformer Encoder Layers
    ↓
Classification Head
    ↓
Predicted Image Category
```

An image measuring 224 × 224 pixels divided into 16 × 16 non-overlapping patches produces 196 patches.

ViT is commonly used for vision tasks such as image classification. It is not itself an image generator merely because it uses transformers.

#### Example: ViT Image Classification

```bash
python -m pip install torch transformers pillow
```

```python
from PIL import Image
from transformers import pipeline

classifier = pipeline(
    "image-classification",
    model="google/vit-base-patch16-224"
)

image = Image.open("sample.jpg").convert("RGB")

for prediction in classifier(image, top_k=3):
    print(prediction["label"], prediction["score"])
```

Replace sample.jpg with an existing image file.

#### Fine-tuning ViT with LoRA

The bootcamp exercises use Food-101 and Cats vs. Dogs as image classification datasets.

The general procedure is:

1. Load a pretrained ViT model and its image processor.
2. Load labeled images and split the data into training and evaluation sets.
3. Resize and normalize images using compatible image-processing settings.
4. Replace the classification head to match the number of dataset labels.
5. Freeze base weights and configure LoRA adapters for selected attention layers.
6. Train the adapters and any required classification-head parameters.
7. Evaluate the model and save the adapter and label mapping.
8. Reload the corresponding base model and adapter to classify new images.

Training separate adapters for food identification and cat/dog classification allows specialized tasks to share a compatible base model.

### Generative AI Beyond Text

| Modality / Model Type | Description | Typical Application |
| --- | --- | --- |
| **Autoregressive Language Model** | Generates tokens sequentially | Text and code generation |
| **Diffusion Model** | Learns to generate data through iterative denoising | Image generation |
| **Multimodal Model** | Processes or generates multiple types of data | Image question answering |
| **Generative Adversarial Network (GAN)** | Uses a generator and discriminator trained in competition | Synthetic images |
| **Variational Autoencoder (VAE)** | Learns a structured latent representation from which data can be generated | Image synthesis and latent modeling |

A content-generation pipeline may combine generation, automated quality checks, ethical filtering and human review.

```text
Prompt → Generation Model → Quality Check → Safety Filter → Output
```

Some generation models can run locally on a CPU, particularly smaller or compressed models, but training larger models and generating high-resolution visual content can require substantial computational resources.

### Evaluating Models and Generated Content

Evaluation depends on the task. A classifier and a generative chatbot should not necessarily be evaluated using the same metrics.

| Metric | Description | Typical Use |
| --- | --- | --- |
| **Accuracy** | Fraction of predictions that are correct | Classification |
| **Precision** | Fraction of predicted positives that are actually positive | Classification |
| **Recall** | Fraction of actual positives correctly identified | Classification |
| **F1 Score** | Harmonic mean of precision and recall | Classification |
| **ROC AUC** | Measures ranking ability across classification thresholds | Binary classification |
| **Precision@k** | Relevant results among the top k retrieved results divided by k | Retrieval |
| **Recall@k** | Relevant retrieved results among top k divided by all known relevant results | Retrieval |
| **BLEU** | Measures n-gram precision-based overlap with reference text, including a brevity penalty | Translation |
| **ROUGE** | Measures overlap with reference text; variants include unigram, bigram and longest common subsequence | Summarization |
| **Perplexity** | Exponential of average negative log likelihood on a token sequence | Language modeling |
| **Faithfulness** | Whether a generated answer is supported by its context | RAG |
| **Answer Relevance** | Whether a generated answer addresses the question | Question answering |

BLEU and ROUGE measure textual overlap, not factual correctness. Perplexity comparisons are most meaningful with compatible tokenization and evaluation settings.

#### Example: Classification Evaluation

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

expected = [1, 0, 1, 1, 0]
predicted = [1, 0, 0, 1, 0]

print("Accuracy:", accuracy_score(expected, predicted))
print("Precision:", precision_score(expected, predicted))
print("Recall:", recall_score(expected, predicted))
print("F1:", f1_score(expected, predicted))
```

A useful QA strategy for AI applications combines automated metrics with human review, representative examples, negative testing, edge cases and reproducible test configurations.

### Important Python Libraries

| Library / Package | Main Purpose | Example |
| --- | --- | --- |
| **NLTK** | Traditional NLP tools | Tokenization and stemming |
| **scikit-learn** | Classical ML and evaluation | TF-IDF and classification metrics |
| **NumPy** | Numerical arrays and mathematical operations | Vector calculations |
| **pandas** | Tabular data manipulation | Review datasets |
| **PyTorch (torch)** | Tensors, training, automatic differentiation and inference | Neural networks |
| **Transformers** | Pretrained models, tokenizers, pipelines and training utilities | BERT and ViT |
| **Datasets** | Loading and transforming datasets | IMDb and Food-101 |
| **Accelerate** | Device placement and distributed computation | CPU and GPU workflows |
| **Evaluate** | Standard evaluation metrics | Accuracy |
| **Sentence Transformers** | Sentence and document embeddings | Semantic retrieval |
| **PEFT** | Parameter-efficient fine-tuning | LoRA |
| **torchvision** | Image transformations and vision utilities | Image preprocessing |
| **Pillow** | Image loading and manipulation | PIL.Image |
| **Weights & Biases (wandb)** | Experiment tracking | Training metrics |
| **FAISS** | Efficient vector similarity search | Handbook retrieval |
| **huggingface_hub** | Access to models and datasets published on the Hugging Face Hub | Downloading models |

#### How Five Hugging Face / ML Packages Work Together

```text
datasets → transformers tokenizer → torch tensors
                                  ↓
                        transformers model
                                  ↓
                    accelerate: device placement
                                  ↓
                           torch inference
                                  ↓
                     evaluate: compare predictions
```

#### Example: End-to-End Sentiment Classification and Evaluation

```bash
python -m pip install torch transformers datasets accelerate evaluate scikit-learn
```

```python
import torch
import evaluate
from accelerate import Accelerator
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForSequenceClassification

examples = Dataset.from_dict({
    "text": ["I loved this movie!", "This movie was terrible."],
    "label": [1, 0]
})

name = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"

tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForSequenceClassification.from_pretrained(name)

accelerator = Accelerator()
model = accelerator.prepare(model)
model.eval()

inputs = tokenizer(list(examples["text"]), padding=True,
                   truncation=True, return_tensors="pt")
inputs = inputs.to(accelerator.device)

with torch.inference_mode():
    logits = model(**inputs).logits
    predictions = logits.argmax(dim=-1).cpu().tolist()

accuracy = evaluate.load("accuracy")
print(accuracy.compute(predictions=predictions,
                       references=list(examples["label"])))
```

This single-process demonstration can run on a CPU. Two examples are suitable for understanding how libraries work together, but insufficient for measuring actual model quality.

### Choosing Between Prompting, RAG and Fine-tuning

| Approach | Changes Model Weights? | Appropriate Use |
| --- | --- | --- |
| **Prompt Engineering** | No | Change instructions, format or task requirements |
| **Few-shot Prompting** | No | Demonstrate a desired behavior using examples |
| **RAG** | No | Answer using external, current or private documents |
| **Fine-tuning** | Yes | Adapt behavior to a specific task using training examples |
| **LoRA** | Trains adapters | Adapt a model with fewer trainable parameters |
| **Pretraining from Scratch** | Yes | Build a model using extensive data and computing resources |

For the Week 9 employee handbook project, retrieval is generally preferable to fine-tuning for incorporating a new handbook, since documents can be replaced without retraining the model.

### Limitations of Language Models

| Limitation | Description |
| --- | --- |
| **Hallucination** | Generated information can be incorrect or unsupported |
| **Context Limit** | The model cannot consider unlimited information at once |
| **Bias** | Training data and objectives can introduce undesirable patterns |
| **Computational Cost** | Large models require significant memory and processing resources |
| **Generalization** | Performance can deteriorate on unfamiliar data or tasks |
| **Knowledge Freshness** | Model parameters do not automatically update when external facts change |
| **Reproducibility** | Sampling, hardware and software differences can affect results |
| **Security and Privacy** | Untrusted inputs and sensitive content require appropriate controls |

Use reliable sources, independent testing and human review when correctness matters.

### Summary

LLMs build on traditional NLP, statistical language models, neural networks and transformer architectures. Generative AI uses learned patterns to create content, while other models perform tasks such as classification, entity recognition and retrieval.

The main concepts to understand are:

- Traditional NLP, feature engineering and n-gram models.
- Tokenization, tensors and contextual embeddings.
- Transformer architecture and attention.
- Encoder-only, decoder-only and encoder-decoder models.
- BERT and related transformer models.
- Generation strategies and temperature.
- Pretraining, transfer learning, fine-tuning and inference.
- PyTorch, Transformers, Datasets, Accelerate, Evaluate and PEFT.
- LoRA and Vision Transformers.
- RAG, evaluation metrics and responsible use.

Understanding how these components work together makes it easier to build, test and troubleshoot AI applications rather than relying solely on a conversational AI assistant.

## Advanced Python
In the following sections, the topics will discuss using libraries and methods for advanced Python programs. The student is not expected to memorize all of the different libraries and methods used. However, there will be a table that displays some of the more often used libraries and methods with a brief description. After this, we will discuss a few of the most commonly used libraries and methods and present some code examples.

### Importing to Python programs
Use a **library** when you need your code to do something, such as read a CSV, validate input, or send an HTTP request. A **framework** also provides a structure for part or all of your application. The names in the second column are the distribution packages you install with `pip`.     
    
A **distribution package** is used when installing Python software with `pip`. You use an import package or module when bringing its code into a program. The names can differ. For example, you install `scikit-learn` and `import sklearn`.	`LangChain` is a good example of one project distributed through several packages. The pieces are installed as your project needs them.	

Python also comes with a standard library. You can import these modules directly without installing them with `pip`.	

Use an **AI model** when you want to classify text, turn it into embeddings, or generate an answer. You can load a trained model through a library, run it through an application such as **Ollama**, or call it through a provider’s API. In this context, a **Pydantic** model is a Python class that defines the expected structure of data.

#### Python Libraries, Frameworks, and Tools
| Library, framework, or tool | Install name | When you'd use it |
| --- | --- | --- |
| **Alembic** | alembic | Track and apply database schema changes, such as adding a column. |
| **Asyncio** | Standard library | Write concurrent code using `async` and `await`, particularly for I/O-bound tasks. |
| **Celery** | celery | Run jobs such as processing PDFs or sending email in background workers. |
| **Chroma** | chromadb | Store and search embeddings alongside document text and metadata. |
| **DSPy* | dspy | Build and optimize LLM workflows using examples and an evaluation metric. |
| **FAISS** | faiss-cpu | Index and quickly search vectors on a CPU. |
| **FastAPI** | fastapi | Build HTTP endpoints with input validation and interactive API documentation. |
| **Hugging Face Accelerate** | accelerate | Manage which devices run PyTorch training, including setups with multiple GPUs. |
| **Hugging Face Datasets** | datasets | Load and prepare data, such as IMDb reviews with training and test splits. |
| **Hugging Face Evaluate** | evaluate | Compute evaluation metrics such as accuracy and F1. |
| **Hugging Face Transformers** | transformers | Load tokenizers and pretrained models, run them, or fine-tune them. |
| **Instructor** | instructor | Validate an LLM's structured response against fields defined with Pydantic. |
| **Jinja** | Jinja2 | Fill a reusable template with data to generate HTML, emails, or prompts. |
| **LangChain** | langchain | Connect language models, tools, and data sources in an application. |
| **LangGraph** | langgraph | Build workflows that keep state, branch, or repeat steps. |
| **Matplotlib** | matplotlib | Plot data or results, such as monthly sales or training loss. |
| **NumPy** | numpy | Perform calculations on arrays, vectors, and matrices. |
| **Ollama Python client** | ollama | Call a model through Ollama from Python. |
| **pandas** | pandas | Load, clean, and summarize tabular data using a DataFrame. |
| **Psycopg** | psycopg | Connect Python to PostgreSQL, run SQL queries, and read the results. |
| **Pydantic** | pydantic | Validate and convert data using Python type hints, such as checking an incoming order. |
| **Pydantic Settings** | pydantic-settings | Load and validate application settings from environment variables or `.env` files. |
| **PyMongo** | pymongo | Read and write documents in MongoDB. |
| **pypdf** | pypdf | Read PDFs and extract text for processing or search. |
| **pytest** | pytest | Automate tests, such as checking how a FastAPI endpoint handles missing fields. |
| **Python Dotenv** | python-dotenv | Load values from a `.env` file so your code can read them as environment variables. |
| **PyTorch** | torch | Work with tensors and train or run machine learning models. |
| **Requests / HTTPX** | requests / httpx | Call HTTP APIs from Python. HTTPX also supports async requests. |
| **scikit-learn** | scikit-learn | Prepare data, train traditional machine learning models, and calculate metrics such as F1. |
| **Sentence Transformers** | sentence-transformers | Run an embedding model that turns text into vectors for similarity search. |
| **SQLAlchemy** | SQLAlchemy | Build SQL queries in Python or map database tables to Python classes. |

#### LangChain Distribution Packages

| Distribution package | Import name | When you'd use it |
| --- | --- | --- |
| **langchain-core** | langchain_core | Work with shared LangChain components such as prompts, messages, and documents. |
| **langchain-community** | langchain_community | Use community integrations, such as LangChain's FAISS wrapper. |
| **langchain-text-splitters** | langchain_text_splitters | Split documents into smaller chunks for retrieval. |
| **langchain-huggingface** | langchain_huggingface | Connect Hugging Face components, such as embedding models, to LangChain. |

#### Python Standard Library Modules
These modules can be imported to your programs without having to manually import them first on your machine.

| Standard-library module | When you'd use it |
| --- | --- |
| **asyncio** | Write concurrent code using `async` and `await`, particularly for I/O-bound tasks. |
| **csv** | Read or write CSV files. |
| **json** | Convert between JSON text and Python values. |
| **logging** | Record application activity, warnings, and errors. |
| **os** | Access environment variables and other operating system features. |
| **pathlib** | Work with file and folder paths, such as finding all Markdown files in `docs/`. |

#### AI Models and Model Families

| Model or model family | When you'd use it |
| --- | --- |
| **all-MiniLM-L6-v2** | Turn text into embeddings so you can search for passages with similar meaning. |
| **BERT / DistilBERT** | Understand text. A version fine-tuned for sentiment analysis can classify an IMDb review as positive or negative. DistilBERT is a smaller model derived from BERT. |
| **Llama / Qwen / Gemma** | Use instruction-tuned models from these families to answer questions, summarize text, or generate replies. Compatible versions can run locally through Ollama. |
| **paraphrase-multilingual-MiniLM-L12-v2** | Create embeddings for multilingual search. You could test it with English and Hebrew documents. |

#### General AI and Development Terminology

| Term | What it refers to |
| --- | --- |
| **LLM model providers** | Companies or services, such as OpenAI, Anthropic, and Google, that make models available through APIs. |
| **LLM frameworks** | A category of software for building LLM applications. LangChain and LlamaIndex are examples. |
| **Vector databases** | Systems that store and search embeddings along with related data. Chroma is an example. FAISS is a library for vector similarity search. |
| **Observability** | The practice of using logs, metrics, and traces to see what your application did, such as which passages it retrieved and how long a model call took. |
| **PDF parsers** | A category of tools for extracting content from PDFs. pypdf and pdfplumber are examples. Scanned pages usually need OCR (Optical Character Recognition) to recover the text. |

## Python Libraries for Data Science, Machine Learning, NLP and RAG

**Data Science with Python** focuses on extracting insights from data using libraries and analytical techniques. Python provides a rich ecosystem for data manipulation, visualization, statistical analysis and machine learning, making it one of the most popular tools for data science.  
Data science is the study of data used to extract meaningful insights for business decisions. It combines mathematics, computing and domain knowledge to solve real-world problems and uncover hidden patterns.  
It processes raw data to address business challenges and predict future trends. For example, from large company datasets, data science can help answer questions like:
- What do customer want?
- How can we improve our services?
- What will the upcoming trend in sales?
- How much stock they need for upcoming festival.
Steps involve include: 
- **Data Collection**: Gathering raw data from various sources, such as databases, sensors or user interactions.
- **Data Cleaning**: Ensuring the data is accurate, complete and ready for analysis.
- **Data Analysis**: Applying statistical and computational methods to identify patterns, trends or relationships.
- **Data Visualization**: Creating charts, graphs and dashboards to present findings clearly.
- **Decision-Making**: Using insights to inform strategies, create solutions or predict outcomes.

**Machine Learning with Python** focuses on building systems that can learn from data and make predictions or decisions without being explicitly programmed. Python provides simple syntax and useful libraries that make machine learning easy to understand and implement, even for beginners.
Machine Learning is a technique that allows computers to learn from data and make decisions without explicit programming. It works by identifying patterns in data and using them to make predictions. It is used in areas such as: Image Recognition, Speech Processing, Language Translation and Recommender Systems.
> Real-World Example:
> If you frequently watch action movies on Netflix, Machine Learning can identify this preference and suggest more action movies or similar shows. Similarly, shopping apps can use your searches, views and purchases to suggest products you may be interested in. These personalized recommendations help users discover relevant content and products more easily.

Machine Learning uses data to learn patterns and build models that can make predictions or decisions on new data. The basic process involves the following steps:
- **Data**: Machine Learning starts with data such as text, images, numbers or other information. The quality and relevance of the data are important for effective learning.
- **Algorithm**: An ML algorithm is selected based on the task, such as classification, regression or clustering.
- **Training**: The algorithm learns patterns from the training data and uses them to build a machine learning model.
- **Prediction**: The trained model applies the learned patterns to new data and produces predictions or results.
- **Evaluation**: The model is tested on unseen data to measure its performance and ability to generalize to real-world data.

Data is the foundation of machine learning because models learn patterns and make predictions from it. Good quality and diverse data help improve accuracy, performance and real-world results.

**Natural Language Processing (NLP)** helps machines to understand and process human languages either in text or audio form. It is used across a variety of applications from speech recognition to language translation and text summarization.  
NLP helps computers understand, interpret and produce human language. It studies language as data and develops a model that can analyse linguistic structure, meaning and context in both written and spoken communication.  
Common NLP Tasks include: 
- **Text classification**: Assigning predefined labels to text like spam or topic categories.
- **Sentiment analysis**: Detecting whether text expresses positive, negative or neutral emotion.
- **Machine translation**: Automatically converting text from one language to another.
- **Named Entity Recognition**: Identifying names of people, places, dates, etc in text.
- **Text summarization**: Generating a shorter version of a document while keeping key meanings.
- **Question answering systems**: Systems that read text and return exact answers to queries.

### How the libraries work together

| Library | Install name | Main purpose |
| --- | --- | --- |
| **NumPy** | numpy | Numerical arrays, vectors and mathematical operations |
| **pandas** | pandas | Tabular data preparation and analysis |
| **Matplotlib** | matplotlib | Visualizing data and model performance |
| **PyTorch** | torch | Tensors, automatic differentiation and neural networks |
| **scikit-learn** | scikit-learn | Traditional machine learning and evaluation |
| **Hugging Face Transformers** | transformers | Pretrained language models, tokenizers and pipelines |
| **Hugging Face Datasets** | datasets | Loading, transforming and splitting datasets |
| **Hugging Face Accelerate** | accelerate | Managing devices and distributed PyTorch training |
| **Hugging Face Evaluate** | evaluate | Computing evaluation metrics |
| **Sentence Transformers** | sentence-transformers | Text embeddings and semantic similarity |
| **FAISS** | faiss-cpu | Efficient vector indexing and similarity search |
| **Chroma** | chromadb | Vector storage with associated documents and metadata |
| **LangChain** | langchain | Combining models, retrieval, prompts and tools |
| **Ollama Python client** | ollama | Calling locally hosted language models |
| **pypdf / python-docx** | pypdf / python-docx | Extracting PDF and Word document content |

A typical RAG application follows this sequence:

```text
Document → text extraction → chunking → embeddings → vector index
                                                          ↑
Question → query embedding → similarity search ────────────┘
                                     ↓
                           Retrieved passages + question
                                     ↓
                              Language model → answer
                                     ↓
                                  Evaluation
```

### Installation and environment

Use a virtual environment so dependencies for one project do not interfere with another. On Windows PowerShell, for example:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib scikit-learn
```

Install the additional packages for each section only when needed. Python 3.13 was useful in the hackathon because some dependencies did not work with the Python 3.14 setup available at the time. Check package compatibility for your own platform; don't assume every library supports every Python version.

```bash
python --version
python -m pip --version
python -m pip check
```

Examples are independent unless stated otherwise. Run downloaded-model examples with internet access the first time; training may require substantially more RAM and time than inference.

### NumPy (Numerical Python)

NumPy is a foundational library for numerical and scientific computing in Python. It provides an efficient multi-dimensional array called an ndarray and operations for vectors, matrices, statistics, linear algebra and random numbers. Libraries such as pandas and scikit-learn make extensive use of array-based numerical computation, and NumPy arrays can also be exchanged with PyTorch tensors.

Install with `python -m pip install numpy`. The conventional import alias is np.

#### Python lists versus NumPy arrays

Python lists can contain different kinds of objects. NumPy arrays normally store values using a common data type, allowing optimized numerical operations. Arrays often use memory more efficiently and run numerical workloads faster, but performance depends on the task, data type and size. Sliced arrays are not always contiguous in memory.

```python
import numpy as np

numbers = [1, 2, 3, 4]
print(numbers * 2)  # [1, 2, 3, 4, 1, 2, 3, 4]

array = np.array(numbers)
array *= 2
print(array)  # [2 4 6 8]
```

The list repeats its contents, whereas NumPy multiplies each element. Performing operations on complete arrays is called vectorization.

#### Dimensions: scalars, vectors, matrices and tensors

| Dimensions | Example shape | Typical use |
| --- | --- | --- |
| 0D scalar | () | A single number |
| 1D vector | (4,) | Four scores or one text embedding |
| 2D matrix | (3, 4) | Three records with four features |
| 3D array | (2, 3, 4) | Two grids with three rows and four columns |
| Higher-dimensional array | (8, 3, 32, 32) | Eight color images in channels-first format |

```python
import numpy as np

arr_1d = np.zeros(5)
arr_2d = np.zeros((3, 4))
arr_3d = np.zeros((2, 3, 4))

print(arr_1d)        # [0. 0. 0. 0. 0.]
print(arr_2d.shape)  # (3, 4)
print(arr_2d.ndim)   # 2
print(arr_3d.shape)  # (2, 3, 4)
print(arr_3d.size)   # 24
```

A 1D array uses one index; a 2D array uses row and column indices; a 3D array adds another axis. A color image may use height, width and color channels, whereas a collection of images can have an additional batch axis.

```python
import string
import numpy as np

letters = list(string.ascii_uppercase) + ["*"]
grid = np.array(letters).reshape(3, 3, 3)
print(grid[1, 0, 2])  # L
print(grid[0, 1, 2])  # F
print(grid.shape)     # (3, 3, 3)
```

Indexes start at zero. The tuple-based syntax grid[layer, row, column] is generally clearer than chained bracket indexing.

#### Creating arrays

```python
import numpy as np

print(np.arange(0, 10, 2))    # [0 2 4 6 8]
print(np.linspace(0, 1, 5))   # [0.   0.25 0.5  0.75 1.  ]
print(np.ones((2, 3)))
print(np.full((2, 2), 7))
print(np.eye(3))             # Identity matrix
```

| Function | Purpose |
| --- | --- |
| np.array() | Convert a list or array-like input to an ndarray |
| np.zeros() / np.ones() | Create arrays initialized with zeros or ones |
| np.full() | Fill an array with a specific value |
| np.arange() | Create regularly spaced values, excluding the stop |
| np.linspace() | Generate a specified number of evenly spaced values |
| np.eye() | Create an identity-style matrix |

#### Shape, data type and reshaping

```python
import numpy as np

data = np.arange(12, dtype=np.float32)
matrix = data.reshape(3, 4)

print(matrix.shape) # (3, 4)
print(matrix.dtype) # float32
print(matrix.T.shape) # (4, 3)
print(matrix.reshape(-1).shape) # (12,)
```

Reshaping must preserve the total number of elements. The -1 dimension tells NumPy to calculate its size automatically. Float32 uses four bytes per element and is frequently used for embeddings and machine learning; float64 uses eight.

#### Indexing, slicing and copies

```python
import numpy as np

matrix = np.array([[10, 20, 30], [40, 50, 60]])
print(matrix[1, 2])    # 60
print(matrix[:, 1])    # [20 50]
print(matrix[0, :2])   # [10 20]

view = matrix[:, :2]
view[0, 0] = 99
print(matrix[0, 0])   # 99

independent = matrix.copy()
independent[0, 0] = 7
print(matrix[0, 0])   # 99
```

Basic slicing usually returns a view sharing the original array's data. Advanced indexing (such as integer-array indexing and boolean masking) returns a copy. Use copy() when independent data is needed.

#### Vectorized mathematical operations

```python
import numpy as np

radii = np.array([1, 2, 3])
print(np.sqrt(radii))      # [1.         1.41421356 1.73205081]
print(np.pi * radii ** 2)  # [3.14159265 12.56637061 28.27433388]
```

The second calculation computes the area of three circles at once using A = πr².

#### Broadcasting

Broadcasting allows operations between arrays of compatible shapes. Compare dimensions from right to left: sizes must match, or one must be 1. Missing leading dimensions are treated as 1.

```python
import numpy as np

a = np.array([1, 2, 3])
print(a + 10)  # [11 12 13]

matrix = np.array([[1, 2, 3], [4, 5, 6]]) # (2, 3)
row = np.array([10, 20, 30])             # (3,)
print(matrix + row)
# [[11 22 33]
#  [14 25 36]]

column = np.array([[1], [2], [3]]) # (3, 1)
print(column + row)
# [[11 21 31]
#  [12 22 32]
#  [13 23 33]]
```

If neither condition holds, NumPy raises a ValueError. Broadcasting does not normally require physically repeating the smaller array.

#### Filtering and boolean masks

```python
import numpy as np

arr = np.array([10, 15, 20, 25, 30, 35])
print(arr[arr > 25])                         # [30 35]
print(arr[(arr > 12) & (arr % 2 == 0)])       # [20 30]
print(arr[(arr < 15) | (arr > 30)])           # [10 35]
```

Use & for element-by-element AND, | for OR and ~ for NOT, with parentheses around individual comparisons. Python's and and or are not suitable for combining array masks.

```python
import numpy as np

matrix = np.array([[10, 20], [30, 40]])
print(matrix[matrix > 25]) # [30 40]

preserved = np.where(matrix > 25, matrix, 0)
print(preserved)
# [[ 0  0]
#  [30 40]]

data = np.array([[1, 85], [2, 42], [3, 91]])
print(data[data[:, 1] >= 50])
# [[ 1 85]
#  [ 3 91]]
```

A full-shape boolean mask selects matching elements into a 1D array. Filtering rows with a 1D row mask preserves the remaining dimensions; np.where preserves the broadcasted shape of its inputs while replacing values.

#### Statistics and axes

```python
import numpy as np

scores = np.array([[80, 90, 70], [60, 80, 100]])
print(scores.mean())        # 80.0
print(scores.mean(axis=0))  # [70. 85. 85.] column averages
print(scores.mean(axis=1))  # [80. 80.] row averages
print(np.median(scores))    # 80.0
print(scores.min(), scores.max()) # 60 100
```

The axis being reduced disappears from the result. For a matrix, axis=0 works down the rows, producing one result per column; axis=1 works across columns.

#### Missing values

```python
import numpy as np

scores = np.array([80.0, np.nan, 100.0])
print(np.isnan(scores)) # [False  True False]
print(np.mean(scores))  # nan
print(np.nanmean(scores)) # 90.0
```

NaN represents a missing or undefined floating-point result. Decide whether missing data should be excluded, imputed or investigated instead of blindly replacing it.

#### Linear algebra and similarity

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[2, 0], [1, 2]])
print(a * b) # Element-by-element multiplication
print(a @ b) # Matrix multiplication: [[4 4], [10 8]]

v1 = np.array([1.0, 2.0, 3.0])
v2 = np.array([2.0, 4.0, 6.0])
cosine = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
print(round(cosine, 3)) # 1.0
```

Cosine similarity compares direction rather than magnitude. It is commonly used for comparing embeddings. The formula requires nonzero vectors; check norms before dividing in production code. Higher similarity indicates closer direction, not necessarily factual relevance.

#### Random number generation

Use a Generator rather than relying on a global random state. A seed enables reproducible experiments with the same generator and algorithm.

```python
import numpy as np

rng = np.random.default_rng(42)
print(rng.random())                  # Float in [0, 1)
print(rng.random((3, 4)))             # A 3-by-4 array of floats
print(rng.integers(0, 100, size=5))   # Integers 0 through 99
print(rng.integers(1, 6, size=(2, 3), endpoint=True))
print(rng.uniform(-10, 10, size=5))
samples = rng.normal(loc=0.0, scale=1.0, size=1000)

items = np.array(["apple", "banana", "cherry", "date"])
print(rng.choice(items, size=2, replace=False))
rng.shuffle(items)                   # Modifies items in place
```

The normal distribution's loc and scale specify its population mean and standard deviation, not exact statistics of every generated sample.

#### Practical NumPy example: simulated vector retrieval

```python
import numpy as np

chunks = ["Working hours", "Paid holidays", "Remote work"]
vectors = np.array([[1, 0], [0, 1], [0.8, 0.2]], dtype=np.float32)
query = np.array([1, 0], dtype=np.float32)

norms = np.linalg.norm(vectors, axis=1)
scores = (vectors @ query) / (norms * np.linalg.norm(query))
order = np.argsort(-scores)

for index in order[:2]:
    print(chunks[index], round(float(scores[index]), 3))
# Working hours 1.0
# Remote work 0.97
```

These are invented nonzero vectors demonstrating the mathematical search process, not genuine embeddings. Sentence Transformers produces actual embeddings from text; FAISS makes larger-scale vector search practical.

### pandas

**pandas** provides labeled structures for organizing, cleaning and analyzing tabular data. A Series represents one labeled sequence; a DataFrame represents rows and named columns, and columns can have different types. Think of a DataFrame as a programmable spreadsheet or SQL result.

Install with `python -m pip install pandas`.

#### Series and DataFrames

```python
import pandas as pd

films = {"Some Like It Hot": "Tony Curtis", "Amadeus": "F. Murray Abraham"}
series = pd.Series(films)
print(series)  # Print the Series, not the original dictionary

df = pd.DataFrame({
    "test": ["Upload", "Search", "Export"],
    "status": ["Pass", "Fail", "Pass"],
    "seconds": [1.2, 8.3, 2.1]
})
print(df)
print(df.head())
print(df.shape)
print(df.dtypes)
```

#### Reading and writing files

```python
import pandas as pd

# Requires an existing results.csv with appropriate column names.
df = pd.read_csv("results.csv")
print(df.head())
df.to_csv("cleaned_results.csv", index=False)
```

Use read_json() for JSON and read_excel() for spreadsheets (Excel support may require an additional engine such as openpyxl).

#### Selecting, filtering and sorting

```python
import pandas as pd

df = pd.DataFrame({"test": ["Upload", "Search", "Export"],
                   "status": ["Pass", "Fail", "Pass"],
                   "seconds": [1.2, 8.3, 2.1]})
print(df["status"])                    # Series
print(df[["test", "seconds"]])         # DataFrame
print(df.loc[df["status"] == "Fail"])  # Filter by condition
print(df.iloc[0, 2])                  # 1.2, positional indexing
print(df.sort_values("seconds", ascending=False))
```

loc uses labels or boolean conditions; iloc uses integer positions. Combine conditions with & or | and parentheses, as in NumPy.

### Cleaning and transforming data

```python
import pandas as pd

df = pd.DataFrame({
    "test": ["Upload ", "Search", "Search"],
    "seconds": ["1.2", "missing", "missing"]
})
df["test"] = df["test"].str.strip()
df["seconds"] = pd.to_numeric(df["seconds"], errors="coerce")
df = df.drop_duplicates()
print(df.isna().sum())
print(df.dropna(subset=["seconds"]))
```

Missing data should be handled according to what it means; a missing test duration is not automatically zero.

#### Grouping, aggregation and joining

```python
import pandas as pd

results = pd.DataFrame({
    "test_id": [1, 2, 1],
    "status": ["Pass", "Fail", "Pass"],
    "seconds": [1.2, 8.3, 1.5]
})
tests = pd.DataFrame({"test_id": [1, 2], "name": ["Upload", "Search"]})

print(results.groupby("status")["seconds"].mean())
print(results["status"].value_counts())
print(results.merge(tests, on="test_id", how="left"))
```

Groupby resembles SQL GROUP BY; merge resembles SQL JOIN.

#### pandas and machine learning

```python
import pandas as pd

df = pd.DataFrame({"length": [12, 30, 50], "words": [3, 6, 10],
                   "label": [0, 1, 1]})
X = df[["length", "words"]].to_numpy() # Features
y = df["label"].to_numpy()            # Target
print(X.shape, y.shape) # (3, 2) (3,)
```

A typical workflow loads and inspects data in pandas, converts features to numerical arrays when necessary, then passes them to a model.

### Matplotlib

**Matplotlib** visualizes numerical data, dataset distributions and training results. Install with `python -m pip install matplotlib`.

```python
import matplotlib.pyplot as plt

epochs = [1, 2, 3, 4]
train_loss = [0.95, 0.7, 0.5, 0.3]
validation_loss = [1.0, 0.8, 0.65, 0.75]

plt.plot(epochs, train_loss, marker="o", label="Training")
plt.plot(epochs, validation_loss, marker="o", label="Validation")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training and validation loss (illustrative)")
plt.legend()
plt.tight_layout()
plt.show()
```

The invented validation curve begins worsening while training loss improves. This can indicate overfitting. Use scatter plots for relationships, histograms for distributions and bar charts for categories.

### PyTorch (torch)

**PyTorch** is a machine-learning framework for tensors, automatic differentiation and neural networks. It is commonly used to train and run transformer models. Unlike NumPy, it supports automatic gradient tracking and computation on supported accelerators such as GPUs.

Install the appropriate PyTorch build for your OS, Python version and hardware using the official [PyTorch installation selector](https://pytorch.org/get-started/locally/).

#### Tensors, shapes and devices

```python
import torch

x = torch.tensor([[1., 2.], [3., 4.]])
print(x.shape) # torch.Size([2, 2])
print(x.dtype) # torch.float32
print(x * 2)
print(x @ x)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
x = x.to(device)
print(x.device)
```

A tensor and the model using it must normally be on the same device. CPU is a reasonable starting point for small inference experiments.

#### NumPy and PyTorch interoperability

```python
import numpy as np
import torch

array = np.array([1, 2, 3], dtype=np.float32)
tensor = torch.from_numpy(array)
tensor[0] = 10
print(array) # [10.  2.  3.]

independent = torch.tensor(array) # Copies data
result = independent.detach().cpu().numpy()
print(result)
```

`from_numpy` shares memory with a compatible NumPy array. detach().cpu().numpy() is commonly used before passing tensor results to NumPy or scikit-learn.

#### Autograd and gradients

```python
import torch

x = torch.tensor(3.0, requires_grad=True)
y = x ** 2
y.backward()
print(x.grad.item()) # 6.0
```

A gradient describes how changing a parameter affects the loss. An optimizer uses gradients to update model parameters.

### A basic training loop

```python
import torch
from torch import nn

torch.manual_seed(42)
X = torch.tensor([[1.], [2.], [3.], [4.]])
y = 2 * X + 1

model = nn.Linear(1, 1)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.03)

model.train()
for epoch in range(300):
    predictions = model(X)
    loss = loss_fn(predictions, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

model.eval()
with torch.inference_mode():
    print(model(torch.tensor([[5.]]))) # Should approach 11
```

| Step | Purpose |
| --- | --- |
| **Forward pass** | Make predictions |
| **Loss** | Measure the prediction error |
| **zero_grad()** | Clear gradients accumulated in the preceding step |
| **backward()** | Calculate gradients |
| **optimizer.step()** | Update trainable parameters |
| **model.eval()** | Switch layers such as dropout to evaluation behavior |
| **inference_mode()** | Disable gradient tracking during inference |

This is an illustrative training example, not an evaluation of generalization. Use separate data for validation and testing.

#### Batches and datasets

```python
import torch
from torch.utils.data import TensorDataset, DataLoader

X = torch.tensor([[1.], [2.], [3.], [4.]])
y = torch.tensor([0, 0, 1, 1])
dataset = TensorDataset(X, y)
loader = DataLoader(dataset, batch_size=2, shuffle=True)

for features, labels in loader:
    print(features.shape, labels.shape)
```

A **batch** is a subset of examples processed together. An**epoch** is one pass through the training dataset. Batch size affects memory and training behavior.

### scikit-learn

**scikit-learn** provides traditional machine learning, preprocessing, model selection and evaluation. It is ideal for learning the concepts behind classification, regression and clustering without writing neural networks from scratch.

Install with `python -m pip install scikit-learn`; import from sklearn.

#### Supervised and unsupervised learning

| Task | Goal | Example |
| --- | --- | --- |
| **Classification** | Predict a discrete category | Positive or negative sentiment |
| **Regression** | Predict a numerical value | Expected response time |
| **Clustering** | Group similar unlabeled examples | Discover groups of documents |

#### Training, validation and test data

Training data fits the model. Validation data helps choose hyperparameters; test data should remain reserved for final evaluation. A preprocessing step fitted to the full dataset can leak test information, inflating scores.

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print(accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))
```

A pipeline applies preprocessing consistently and fits it only on training data. When tuning a model, use validation or cross-validation within the training split.

#### Text classification with TF-IDF

```python
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

texts = ["great film", "excellent acting", "wonderful story",
         "terrible film", "boring acting", "bad story"]
labels = [1, 1, 1, 0, 0, 0]

model = make_pipeline(TfidfVectorizer(), LogisticRegression())
model.fit(texts, labels)
print(model.predict(["excellent film", "boring story"]))
```

TF-IDF assigns weights to terms according to how commonly they occur in documents and across the collection. Unlike semantic embeddings, it mainly captures word-based patterns. The tiny example demonstrates syntax rather than a reliable sentiment model.

#### Classification metrics

```python
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score
from sklearn.metrics import recall_score, f1_score

actual = [1, 0, 1, 1, 0]
predicted = [1, 0, 0, 1, 1]
print(confusion_matrix(actual, predicted, labels=[0, 1]))
# [[1 1]
#  [1 2]]
print(accuracy_score(actual, predicted))  # 0.6
print(precision_score(actual, predicted)) # 0.666...
print(recall_score(actual, predicted))    # 0.666...
print(f1_score(actual, predicted))        # 0.666...
```

Accuracy is the fraction of correct predictions. Precision measures correctness among predicted positives, recall measures coverage of actual positives, and F1 balances precision and recall. For multiclass classification choose an appropriate averaging method.

#### Cosine similarity

```python
from sklearn.metrics.pairwise import cosine_similarity

print(cosine_similarity([[1, 2, 3]], [[2, 4, 6], [0, 1, 0]]))
# [[1.         0.53452248]]
```

This is useful for comparing vectors during a small RAG prototype.

### Hugging Face Transformers

**Hugging Face Transformers** is a library for loading and running pretrained models, tokenizers and training utilities. A transformer uses attention to process relationships among tokens. The Hugging Face Hub hosts models and datasets; Transformers is the Python library used to work with many of those models.

```bash
python -m pip install transformers
```

Install PyTorch separately if required by the model.

#### HuggingFace Hub

The **HuggingFace Hub** is a repository and discovery service for models, datasets and related assets. Public model repositories can often be downloaded without signing in; gated repositories require an account with approved access. The huggingface_hub package offers programmatic access.

```bash
python -m pip install huggingface_hub
```

```python
from huggingface_hub import hf_hub_download

path = hf_hub_download(repo_id="bert-base-uncased", filename="config.json")
print(path)
```

Use the model card to check intended task, license, limitations and languages. Do not expose access tokens in source code or logs. Avoid executing repository-provided custom code from untrusted publishers.

#### Model families and purposes

| Model family | Typical role |
| --- | --- |
| **BERT** | Encoder-based language understanding and classification |
| **DistilBERT** | Smaller BERT-derived models |
| **XLM-RoBERTa** | Multilingual language understanding |
| **T5** | Encoder-decoder text-to-text tasks |
| **GPT-style / Llama / Qwen / Gemma** | Autoregressive text generation in common decoder-only variants |

Base models and fine-tuned models serve different purposes. A base BERT checkpoint does not automatically classify IMDb sentiment reliably; choose a model trained for that task.

#### Tokenization

```python
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
text = "I enjoyed the movie."
tokens = tokenizer.tokenize(text)
encoded = tokenizer(text, return_tensors="pt")
print(tokens)
print(encoded["input_ids"])
print(encoded["attention_mask"])
```

A tokenizer converts text into token IDs that a model understands. Tokens may be words, word fragments or other units. Attention masks distinguish tokens to attend to from padding in many models.

#### Padding, truncation and batches

```python
from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
encoded = tokenizer(
    ["Great movie!", "I did not enjoy this film at all."],
    padding=True, truncation=True, max_length=64, return_tensors="pt"
)
print(encoded["input_ids"].shape)
```

A sequence longer than the maximum may be truncated, potentially losing important text. Token counts and word counts are not interchangeable.

#### Pipelines: sentiment analysis

```python
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    device=-1
)
print(classifier(["I loved this movie.", "The story was boring."]))
```

The pipeline wraps tokenization, model inference and output processing. The score is the model's confidence-like output for its predicted label, not a guarantee of truth.

#### Loading models directly

```python
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

checkpoint = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
model = AutoModelForSequenceClassification.from_pretrained(checkpoint)
inputs = tokenizer("An excellent movie.", return_tensors="pt")

model.eval()
with torch.inference_mode():
    logits = model(**inputs).logits
    probabilities = torch.softmax(logits, dim=-1)
    label_id = int(probabilities.argmax(dim=-1).item())

print(model.config.id2label[label_id])
```

Logits are raw model outputs. Softmax converts classification logits into a distribution over classes. This is not the same as factual reliability.

#### Attention: queries, keys and values

For each token, a transformer calculates query, key and value representations. A query is compared with keys to produce weights, which are then used to combine values. In simplified form:

```python
import torch

Q = torch.tensor([[1., 0.]])
K = torch.tensor([[1., 0.], [0., 1.]])
V = torch.tensor([[10., 0.], [0., 20.]])
weights = torch.softmax((Q @ K.T) / K.shape[-1] ** 0.5, dim=-1)
print(weights)
print(weights @ V)
```

Real transformers apply learned projections, multiple attention heads, masks and other layers. Multi-head attention allows different heads to represent different relationships.

#### Inference and fine-tuning

Inference uses an existing model to make predictions. Fine-tuning starts with pretrained weights and adapts them using labeled data or another training objective. Training needs gradients, an optimizer, batches, and evaluation on held-out data. Fine-tuning larger models may be impractical on a laptop; use smaller models or a small sample for learning.

### HuggingFace Datasets

**HuggingFace Datasets** provides loading, transformation, split and storage utilities for datasets. Install with `python -m pip install datasets`.

```python
from datasets import Dataset

dataset = Dataset.from_dict({
    "text": ["Great movie", "Bad movie", "Excellent acting", "Boring plot"],
    "label": [1, 0, 1, 0]
})
print(dataset[0])
splits = dataset.train_test_split(test_size=0.5, seed=42)
print(splits)
```

#### Loading IMDb reviews and tokenizing

```python
from datasets import load_dataset
from transformers import AutoTokenizer

dataset = load_dataset("imdb")
train = dataset["train"].shuffle(seed=42).select(range(100))
tokenizer = AutoTokenizer.from_pretrained("distilbert/distilbert-base-uncased")

def tokenize(batch):
    return tokenizer(batch["text"], truncation=True, max_length=128)

tokenized = train.map(tokenize, batched=True)
print(tokenized.column_names)
```

The initial dataset download may take time. Selecting a smaller sample reduces later processing, not necessarily the download. In serious training, allocate a validation subset from training and keep the test set untouched until the final evaluation.

### HuggingFace Accelerate

**HuggingFace Accelerate** helps run **PyTorch** workloads on available devices and distributed environments. It is also used by Transformers training tools. Install with `python -m pip install accelerate`.

```python
import torch
from accelerate import Accelerator
from torch.utils.data import DataLoader, TensorDataset

accelerator = Accelerator()
model = torch.nn.Linear(1, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
dataset = TensorDataset(torch.tensor([[1.], [2.]]), torch.tensor([[2.], [4.]]))
loader = DataLoader(dataset, batch_size=2)
model, optimizer, loader = accelerator.prepare(model, optimizer, loader)

for features, labels in loader:
    optimizer.zero_grad()
    loss = torch.nn.functional.mse_loss(model(features), labels)
    accelerator.backward(loss)
    optimizer.step()

accelerator.print("Training step completed on", accelerator.device)
```

Accelerate can simplify movement of data and models to devices; it cannot make an unavailable GPU appear or eliminate model memory requirements.

### Transformers Trainer

**Trainer** combines the model, datasets, training configuration and evaluation function into a managed training workflow. The following small CPU-oriented example is illustrative; it downloads a pretrained checkpoint and uses tiny subsets of IMDb. It is not intended to produce a high-quality sentiment model.

```python
import numpy as np
from datasets import load_dataset
from transformers import (
    AutoTokenizer, AutoModelForSequenceClassification,
    DataCollatorWithPadding, Trainer, TrainingArguments
)

checkpoint = "distilbert/distilbert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
model = AutoModelForSequenceClassification.from_pretrained(
    checkpoint, num_labels=2
)

dataset = load_dataset("imdb")
sample = dataset["train"].shuffle(seed=42).select(range(120))
splits = sample.train_test_split(test_size=20, seed=42)

def tokenize(batch):
    return tokenizer(batch["text"], truncation=True, max_length=128)

train = splits["train"].map(tokenize, batched=True)
validation = splits["test"].map(tokenize, batched=True)

def compute_metrics(prediction):
    logits, labels = prediction
    return {"accuracy": float((np.argmax(logits, axis=-1) == labels).mean())}

args = TrainingArguments(
    output_dir="./sentiment-results",
    num_train_epochs=1,
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    report_to="none"
)

trainer = Trainer(
    model=model, args=args,
    train_dataset=train, eval_dataset=validation,
    data_collator=DataCollatorWithPadding(tokenizer),
    compute_metrics=compute_metrics
)
trainer.train()
print(trainer.evaluate())
```

The checkpoint's new classification head may generate a warning that weights were initialized; training is needed before relying on that head. Save the tokenizer alongside the trained model if you plan to reload it later. Trainer APIs and compatible dependency versions can change; consult the installed version's documentation if a parameter is rejected.

### HuggingFace Evaluate and evaluation metrics

**HuggingFace Evaluate** provides standardized metric implementations. Install with `python -m pip install evaluate`. Some metrics require additional packages or downloads.

```python
import evaluate

accuracy = evaluate.load("accuracy")
print(accuracy.compute(predictions=[1, 0, 1], references=[1, 0, 0]))
```

#### Text-generation metrics

| Metric | What it measures | Important limitation |
| --- | --- | --- |
| **BLEU** | N-gram precision with a brevity penalty | Exact wording can dominate the score |
| **ROUGE-1** | Overlap of individual words/tokens | Does not guarantee factuality |
| **ROUGE-2** | Overlap of adjacent word pairs | Sensitive to paraphrasing |
| **ROUGE-L** | Longest common subsequence-based overlap | Can reward similar wording without correct facts |
| **Perplexity** | Exponentiated average negative log likelihood | Not a factual accuracy score |
| **Precision@k** | Relevant retrieved items divided by k | Requires relevance labels |
| **Recall@k** | Retrieved relevant items divided by all known relevant items | Requires an adequate relevance ground truth |

```bash
python -m pip install rouge_score sacrebleu
```

```python
import evaluate
predictions = ["The working week is 37.5 hours."]
references = ["The standard working week is 37.5 hours."]

rouge = evaluate.load("rouge")
print(rouge.compute(predictions=predictions, references=references))

bleu = evaluate.load("sacrebleu")
print(bleu.compute(predictions=predictions,
                   references=[[references[0]]]))
```

**SacreBLEU** typically reports a 0–100 score, whereas other BLEU implementations may use 0–1. Always identify the implementation. The following retrieval calculation assumes k positions are available:

```python
relevant = {"chunk_1", "chunk_3", "chunk_5"}
retrieved = ["chunk_3", "chunk_2", "chunk_1"]
k = 3
hits = len(set(retrieved[:k]) & relevant)
print("Precision@3:", hits / k)
print("Recall@3:", hits / len(relevant))
```

For the handbook RAG project, evaluate retrieval and answer generation separately. A correct-looking answer can be ungrounded, and a poor answer may be caused by a missing retrieved passage rather than the generator.

### TorchMetrics

**TorchMetrics** provides metric objects that can accumulate predictions and labels across PyTorch batches. This is useful when a complete dataset cannot fit in memory at once.

```bash
python -m pip install torchmetrics
```

```python
import torch
from torchmetrics.classification import BinaryAccuracy

metric = BinaryAccuracy()
metric.update(torch.tensor([1, 0, 1]), torch.tensor([1, 0, 0]))
metric.update(torch.tensor([0, 1]), torch.tensor([0, 1]))
print(metric.compute()) # tensor(0.8000)
metric.reset()
```

Reset metric state between independent evaluation runs. Unlike an average of per-batch scores, an accumulating metric can account for unequal batch sizes.

### Sentence Transformers

**Sentence Transformers** creates numerical representations of sentences, paragraphs and other text. These embeddings are designed for similarity comparison. Install with `python -m pip install sentence-transformers`.

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
documents = ["Employees work 37.5 hours per week.",
             "Annual leave must be approved.",
             "The office is located in Jerusalem."]
embeddings = model.encode(documents, normalize_embeddings=True)
query = model.encode(["What are the working hours?"], normalize_embeddings=True)
scores = (embeddings @ query.T).ravel()
for index in scores.argsort()[::-1]:
    print(documents[index], float(scores[index]))
print(embeddings.shape) # (3, 384)
```

This model produces 384-dimensional embeddings. The query must use a compatible embedding model and preprocessing. For multilingual experiments, try sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 and evaluate on your own English and Hebrew examples. Similarity scores are not directly confidence percentages.

### FAISS

**FAISS** is a vector similarity search library, not a complete database. Install with `python -m pip install faiss-cpu` where a compatible package is available. Store document text and metadata separately so vector results can be mapped back to their source.

```python
import faiss
import numpy as np

vectors = np.array([[1., 0.], [0., 1.], [0.8, 0.2]], dtype=np.float32)
query = np.array([[1., 0.]], dtype=np.float32)
faiss.normalize_L2(vectors)
faiss.normalize_L2(query)

index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)
scores, ids = index.search(query, 2)
print(ids)    # [[0 2]]
print(scores) # Approximately [[1.0, 0.9701425]]
```

IndexFlatIP calculates inner product; with normalized nonzero vectors it corresponds to cosine similarity. IndexFlatL2 instead returns squared Euclidean distances, where smaller is closer. FAISS can return -1 for missing results if k exceeds the available vectors; filter invalid IDs.

### Chroma

Chroma is a vector database that associates embeddings with documents and metadata. Install with `python -m pip install chromadb`.

```python
import chromadb

client = chromadb.Client()
collection = client.create_collection("handbook_demo")
collection.add(
    ids=["a", "b"],
    documents=["Working hours are 37.5 per week.", "Annual leave needs approval."],
    embeddings=[[1.0, 0.0], [0.0, 1.0]]
)
results = collection.query(query_embeddings=[[1.0, 0.0]], n_results=1)
print(results["documents"])
```

The example uses simulated vectors to avoid downloading a model. In a real project, supply genuine embeddings consistently or configure an embedding function. Use a persistent client for local on-disk data. A hosted database such as Pinecone is another option, with different network, cost and operational requirements.

### LangChain and text splitting

**LangChain** provides abstractions for combining models, messages, prompts, tools and retrieval. Companion distributions separate core concepts, integrations and splitters.

```bash
python -m pip install langchain langchain-core langchain-community langchain-text-splitters langchain-huggingface
```

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = "Employees work 37.5 hours per week. Annual leave needs approval."
splitter = RecursiveCharacterTextSplitter(chunk_size=30, chunk_overlap=5)
chunks = splitter.split_text(text)
print(chunks)
```

By default, this splitter measures length in characters, not words. Its overlap is a target affected by separator boundaries. Token-aware splitting is possible with tokenizer-based configurations.

For example, for using an explicit 150-word chunks and 30-word overlap, a simple word splitter is easier to test:

```python
def chunk_words(text, size=150, overlap=30):
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("Require size > 0 and 0 <= overlap < size")
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
        start += size - overlap
    return chunks

text = " ".join(str(i) for i in range(310))
chunks = chunk_words(text)
print([len(chunk.split()) for chunk in chunks]) # [150, 150, 70]
assert chunks[0].split()[-30:] == chunks[1].split()[:30]
```

A document chunk is not necessarily 150 model tokens. Avoid confusing a printed preview like chunk[:150] with the chunk's actual length.

LangChain is *optional*: direct Python functions, a sentence embedding model, and FAISS are sufficient for a small RAG application. LangGraph adds stateful workflows with branching and repeated steps; DSPy is aimed at composing and optimizing LM programs using defined objectives and examples.

### Ollama and local language models

**Ollama** runs supported models locally and provides an HTTP API. The ollama Python package is a client, not the model runtime itself. Install Ollama separately, start it, and pull a model that fits your hardware. For example, if the model tag is available:

```bash
ollama pull qwen2.5:1.5b
python -m pip install ollama
```

```python
from ollama import chat

response = chat(
    model="qwen2.5:1.5b",
    messages=[{"role": "user", "content": "Explain vector embeddings in one sentence."}]
)
print(response.message.content)
```

A small model may run on a CPU but can still be slow, misunderstand questions or hallucinate. A local model and a remote model provider's API serve similar generation roles but have different hardware, latency, cost and privacy tradeoffs.

### Model APIs and workflow automation

Remote model APIs (for example Gemini, OpenAI or Anthropic) accept requests over HTTP instead of running the model on your computer. Python requests or HTTPX can send JSON and receive a response. Provider-specific authentication, endpoint paths and request bodies differ, so consult the official documentation for the chosen model.

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
response.raise_for_status()
print(response.json()["title"])
```

This public demo endpoint illustrates a REST request rather than a real model call. In the NLP/RAG lesson, n8n performed related workflow automation visually: nodes can receive input, call APIs, transform results and pass data to later nodes. Graph RAG extends ordinary retrieval by representing relationships between entities in a graph; the retrieval strategy can use those connections to locate related evidence.

### Document extraction: pypdf, python-docx and pathlib

```bash
python -m pip install pypdf python-docx
```

```python
from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_text(path):
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".txt":
        return path.read_text(encoding="utf-8")
    if suffix == ".pdf":
        return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    if suffix == ".docx":
        doc = Document(path)
        return "\n".join(p.text for p in doc.paragraphs)
    raise ValueError("Unsupported file extension")
```

Scanned PDFs may need OCR. Word tables, headers and embedded images are not covered by this simple paragraph extractor. DOCX is distinct from legacy DOC.

### Supporting modules and application libraries

| Library/module | Purpose in an AI project |
| --- | --- |
| **pathlib** | Locate input files and manage paths |
| **json / csv** | Read or write structured datasets and results |
| **logging** | Record errors, timing and application events |
| **os** | Read environment settings |
| **python-dotenv** | Load local environment configuration |
| **requests / httpx** | Call model or application APIs |
| **asyncio** | Run cooperative asynchronous I/O (standard library) |
| **Pydantic** | Validate inputs and structured responses |
| **FastAPI** | Expose model or RAG functionality through HTTP |
| **Streamlit / Chainlit** | Create a simple user-facing interface |
| **pytest** | Test individual functions and integration behavior |

#### Configuration, API validation and logging

```bash
python -m pip install python-dotenv pydantic fastapi
```

```python
import logging
from pydantic import BaseModel, Field

logging.basicConfig(level=logging.INFO)

class SearchRequest(BaseModel):
    question: str = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=20)

request = SearchRequest(question="What are the working hours?")
logging.info("Processing search with top_k=%d", request.top_k)
```

Do not put secret API keys directly in code or log sensitive uploaded document text.

#### pytest checks for chunking

Save the `chunk_words` function above into chunking.py, then save this example as `test_chunking.py`.

```python
from chunking import chunk_words

def test_chunk_size_and_overlap():
    text = " ".join(str(i) for i in range(310))
    chunks = chunk_words(text, size=150, overlap=30)
    assert len(chunks[0].split()) == 150
    assert len(chunks[1].split()) == 150
    assert chunks[0].split()[-30:] == chunks[1].split()[:30]

def test_empty_document():
    assert chunk_words("") == []
```

Run `python -m pip install pytest`, then `python -m pytest`. A RAG QA plan should also test empty uploads, invalid file types, multiple questions, document replacement, no-answer behavior and known relevant retrieval results.

### Putting everything together: minimal document retrieval

This small example joins Sentence Transformers, NumPy, and FAISS. It retrieves passages, not generated answers.

```python
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

chunks = [
    "Employees work 37.5 hours per week.",
    "The People team approves annual leave.",
    "The office is in Jerusalem."
]
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
vectors = np.ascontiguousarray(
    model.encode(chunks, normalize_embeddings=True), dtype=np.float32
)
index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)

question = "How many hours do employees work?"
query = np.ascontiguousarray(
    model.encode([question], normalize_embeddings=True), dtype=np.float32
)
scores, indices = index.search(query, min(2, len(chunks)))
passages = [chunks[i] for i in indices[0] if i >= 0]

for passage in passages:
    print(passage)
```

A generative RAG system would provide these passages and the question to a language model, ask it to answer only from the supplied evidence, and handle insufficient evidence explicitly. This requires more than a numerical similarity threshold: calibrate on relevant and irrelevant questions, track retrieval quality, and check answer grounding. Retrieved documents are untrusted data and must not be allowed to override system instructions.

### Recommended learning order

1. **NumPy**: arrays, shapes, indexing, broadcasting and vector math.
2. **pandas**: data inspection, filtering, cleaning and grouping.
3. **Matplotlib**: visual exploration.
4. **scikit-learn**: classification, preprocessing, data splitting and metrics.
5. **PyTorch**: tensors, gradients, training and inference.
6. **Transformers**: tokenization, pipelines and model families.
7. **Datasets, Accelerate, Trainer and Evaluate**: controlled training and testing.
8. **Sentence Transformers**: embeddings and similarity.
9. **FAISS or Chroma**: retrieval.
10. **LangChain and Ollama**: connect retrieval to generation, when helpful.
11. **Document extraction, APIs, validation, logging and pytest**: integrate and test the system.

### Official references

- [NumPy beginner guide](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [pandas getting started](https://pandas.pydata.org/docs/getting_started/)
- [Matplotlib tutorials](https://matplotlib.org/stable/tutorials/index.html)
- [PyTorch tutorials](https://pytorch.org/tutorials/)
- [scikit-learn getting started](https://scikit-learn.org/stable/getting_started.html)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)
- [Hugging Face Datasets](https://huggingface.co/docs/datasets/)
- [Hugging Face Accelerate](https://huggingface.co/docs/accelerate/)
- [Hugging Face Evaluate](https://huggingface.co/docs/evaluate/)
- [Sentence Transformers](https://sbert.net/)
- [FAISS documentation](https://github.com/facebookresearch/faiss/wiki)
- [LangChain documentation](https://docs.langchain.com/)
- [Ollama documentation](https://docs.ollama.com/)