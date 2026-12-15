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
```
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
``` 
const fruits = ['banana', 'pear', 'apple']
const morefruits = [...fruits]
console.log(morefruits)
// [ 'banana', 'pear', 'apple' ]
```
* **push()**: Use the `push()` operator to append a value to the end of an array. You can add multiple items to an array using this method.
```
fruits.push('mango')
console.log(fruits)
// [ 'banana', 'pear', 'apple', ‘mango’ ]
```
* **unshift()**: To add a value to the beginning of an array, use unshift(). You can add multiple items to an array using this method.
```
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
```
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
```
const list = [1, 2, 3, 4, 5]
const [first, second, third, fourth, fifth] = list
```  
You can also use a **spread operator** to make a new array with values from the original array.
```
const list = [1, 2, 3, 4, 5]
const [first, second, ...others] = list
```  
`others` is an array containing [3, 4, 5].
* **includes()**  
You can check if an array contains a value using the `includes()` method.
```
const list = [1, 2, 3, 4]
list.includes(1) // true
list.includes(5) // false
```
### Conditionals
#### if, else if, and else
Where Python uses `elif`, JavaScript uses `else if`. Put the condition inside parentheses and the code to run inside curly braces.
```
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
```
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
```
const age = 20
const ticketType = age >= 18 ? 'Adult' : 'Child'
console.log(ticketType)  // Adult
```
### Loops
#### for
A regular for loop has three parts. First, you set the starting value. Then you specify how long the loop should continue. Finally, you specify what changes after each iteration.
```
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
```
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
```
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
```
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
```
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
```
const prices = [7, 12, 10]
const total = prices.reduce((sum, price) => {
  return sum + price
}, 0)
console.log(total)  // 29
```
If you use curly braces with `reduce()`, remember to return the updated accumulator. The next iteration uses that returned value as its sum.
#### slice(), splice(), and sort()
* **slice()** returns a portion of an array. The ending index is excluded. **splice()** changes the original array and returns the removed items.
```
const fruits = ['banana', 'pear', 'apple', 'mango']
console.log(fruits.slice(1, 3)) // ['pear', 'apple'] - Starts at index 1, goes until index 3.
console.log(fruits.splice(1, 1, 'kiwi')) // ['pear'] - Starts at index 1, removes 1 item and swaps it for 'kiwi'
console.log(fruits) // ['banana', 'kiwi', 'apple', 'mango']
```
**sort()** changes the original array too. When sorting numbers, pass a comparison function because the default sort compares values as strings. You can copy the array first if you still need the original order.
```
const numbers = [10, 2, 30]
const sorted = [...numbers].sort((a, b) => a - b) // The spread operator fills in sorted with the values from array numbers.
console.log(sorted)   // [2, 10, 30]
console.log(numbers)  // [10, 2, 30]
```
### Objects
A JavaScript object stores named properties. You can think of a plain object as similar to a Python dictionary.
```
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
```
const original = { title: 'Jaws', year: 1975 }
const sameMovie = original
const copy = { ...original }
sameMovie.year = 2000
console.log(original.year)  // 2000
console.log(copy.year)      // 1975
```
`sameMovie` and `original` each refer to the same object. The spread operator `{ ...original }` makes a shallow copy, which means it copies the top-level properties. If a property contains another object or array, both copies still refer to that nested value.
 #### Working with object properties
```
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
```
const movie = { title: 'Jaws', rating: 0 }
console.log(movie.director?.name ?? 'Unknown')  // Unknown
console.log(movie.rating ?? Unrated') // 0
```
The 0 is kept because `??` only looks for null or undefined. `||` would use the fallback for 0 as well.
### Object-oriented programming
A class gives you a way to create several objects with the same set of properties and methods. `constructor()` runs when you create an object with `new`. In this example, `this` refers to the object you are creating or calling the method on.
```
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
```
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
    ```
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
    ```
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
    ```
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
```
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
```
console.log('First')
setTimeout(() => {
  console.log('Third')
}, 0)

console.log('Second')
```
The output is First, Second, then Third. A delay of 0 means the timer callback can run once the current code has finished and the event loop can run it. It still has to wait for `console.log('Second')`.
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
```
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
    ```
    myNum = Math.random();
    console.log(myNum); // 0.6312331225516274
    ```
* **JSON.parse()**: Parses a JSON-formatted string and converts it into a native JavaScript value or object.  
    ```
    const jsonString = '{"name": "Alex", "age": 30, "isAdmin": false}';
    const user = JSON.parse(jsonString);

    console.log(user.name); // "Alex"
    console.log(user.age);  // 30
    ```
* **JSON.stringify()**: Converts a JavaScript value (usually an object or array) into a JSON-formatted string
    ```
    const user = { name: "Alex", age: 28, isAdmin: false };
    const jsonString = JSON.stringify(user);

    console.log(jsonString); 
    // Output: '{"name":"Alex","age":28,"isAdmin":false}'
    ```
    ```
    const filteredJson = JSON.stringify(user, ["name", "isAdmin"]);

    console.log(filteredJson); 
    // Output: '{"name":"Alex","isAdmin":false}'
    ```
* **Set**: Stores unique values of any type — whether primitive values or object references. Unlike arrays, a Set automatically ignores duplicate entries and preserves the insertion order of its elements. You create a Set using the `new Set()` constructor, optionally passing in an iterable like an array.
    ```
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
    ```
    const userRoles = new Map();

    // Set key-value pairs
    userRoles.set('Alice', 'Admin');
    userRoles.set('Bob', 'Editor');

    console.log(userRoles.get('Alice')); // 'Admin'
    console.log(userRoles.has('Bob'));   // true
    console.log(userRoles.size);         // 2

    ```
    One thing to watch for is that `+` can add numbers **or** join strings. Input values from a form are *strings*, so convert them before doing arithmetic.
    ```
    console.log('5' + 2) // '52'
    console.log(Number('5') + 2) // 7
    ```
### ES modules
As a program grows, you can split it into separate files. Use export in the file that provides a function and import in the file that uses it.
```
// math.js
export function add(a, b) {
  return a + b
}
```
```
// app.js
import { add } from './math.js'

console.log(add(3, 5))  // 8
```
If you run this in the browser, load the main file with `<script type="module" src="app.js"></script>` and serve the page through a local web server.

### RegExp - Regular expressions
A regular expression, or RegExp, describes a pattern to look for in a string. Use `.test()` when you want a true or false answer.
```
const startsWithThreeDigits = /^\d{3}/

console.log(startsWithThreeDigits.test('123 Main Street'))  // true

console.log(startsWithThreeDigits.test('Main Street 123'))  // false
```
The `/` characters surround the pattern. `^` means the beginning of the string, `\d` means a digit, and `{3}` means three of the preceding item.

## TypeScript
TypeScript is an open-source programming language developed by Microsoft that builds on JavaScript by adding a static type system. It supports familiar JavaScript features such as variables, arrays, functions, classes, DOM events, and asynchronous operations, but it also helps developers detect mistakes before their programs run. A TypeScript compiler checks the types and translates TypeScript code into JavaScript, which can then run in a browser or in a runtime such as Node.js. Type annotations are removed during compilation, so they do not validate incoming data at runtime.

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
| Optional	| The caller can leave it out. Inside the function it may be undefined. |	`title?: string` |
| Default	| The function supplies a value if the caller omits it or passes undefined.	| `name: string = "Guest"` |
| Rest|	The remaining arguments are collected in an array. The rest parameter goes last.	| `...numbers: number[]`|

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
|Pick	|Keeps selected properties	| `Pick<Product, "id" \| "name">`|
|Omit	| Removes selected properties	| `Omit<Product, "id">`|
|Partial	| Makes all properties optional	| `Partial<Product>`|
|Required	| Makes all properties required	| `Required<Product>`|
|Readonly	| Prevents top-level property reassignment through the type	| `Readonly<Product>`|
|Record	| Describes an object with the given keys and value type	| `Record<"pending" \| "done", number>`|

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

An enum defines a named set of *possible values*. String enums are useful for fixed categories, but a union of string literals is often simpler when you only need type checking.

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

## React

React is an open-source JavaScript library originally developed at Facebook (now Meta) for creating interactive user interfaces. It allows developers to divide a web application into small, reusable pieces called components, each of which can have its own appearance and behavior. Instead of manually finding HTML elements and changing the DOM every time data changes, developers describe what the interface should look like, and React updates the necessary parts of the DOM. React works with HTML, CSS, JavaScript, and TypeScript; it is not a replacement for any of these languages.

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

Make sure Node.js and npm are installed. Vite is a development and build tool that can set up a small React project. Use a current supported Node.js version that satisfies Vite's requirements.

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

JSX is a syntax extension used to describe an interface inside JavaScript. It resembles HTML, but is transformed into JavaScript by the build tool before execution. Curly braces allow JavaScript expressions to be inserted into markup.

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
| class | className |
| for (on a label) | htmlFor |
| onclick | onClick |
| img tag without a closing slash | Self-closing img tag |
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

Props are values supplied to a component by its parent. They work like function arguments and should be treated as read-only. One component can be reused with different prop values.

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

The children prop lets a component wrap content provided by another component. This is useful for reusable cards, panels and layouts.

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

State is data that a component remembers between renders. The useState hook returns the current value and a setter function. Calling the setter queues a state update rather than immediately changing the variable in the current function call.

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

The JavaScript map method is often used to turn data into a list of components. Each item needs a stable key that is unique among its siblings. Keys help React associate an item with its existing component when the list changes.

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

Hooks are React functions that allow function components to use React features such as state, context, references and effects.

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
| langchain-core | langchain_core | Work with shared LangChain components such as prompts, messages, and documents. |
| langchain-community | langchain_community | Use community integrations, such as LangChain's FAISS wrapper. |
| langchain-text-splitters | langchain_text_splitters | Split documents into smaller chunks for retrieval. |
| langchain-huggingface | langchain_huggingface | Connect Hugging Face components, such as embedding models, to LangChain. |

#### Python Standard Library Modules

| Standard-library module | When you'd use it |
| --- | --- |
| asyncio | Write concurrent code using `async` and `await`, particularly for I/O-bound tasks. |
| csv | Read or write CSV files. |
| json | Convert between JSON text and Python values. |
| logging | Record application activity, warnings, and errors. |
| os | Access environment variables and other operating system features. |
| pathlib | Work with file and folder paths, such as finding all Markdown files in `docs/`. |

#### AI Models and Model Families

| Model or model family | When you'd use it |
| --- | --- |
| all-MiniLM-L6-v2 | Turn text into embeddings so you can search for passages with similar meaning. |
| BERT / DistilBERT | Understand text. A version fine-tuned for sentiment analysis can classify an IMDb review as positive or negative. DistilBERT is a smaller model derived from BERT. |
| Llama / Qwen / Gemma | Use instruction-tuned models from these families to answer questions, summarize text, or generate replies. Compatible versions can run locally through Ollama. |
| paraphrase-multilingual-MiniLM-L12-v2 | Create embeddings for multilingual search. You could test it with English and Hebrew documents. |

#### General AI and Development Terminology

| Term | What it refers to |
| --- | --- |
| LLM model providers | Companies or services, such as OpenAI, Anthropic, and Google, that make models available through APIs. |
| LLM frameworks | A category of software for building LLM applications. LangChain and LlamaIndex are examples. |
| Vector databases | Systems that store and search embeddings along with related data. Chroma is an example. FAISS is a library for vector similarity search. |
| Observability | The practice of using logs, metrics, and traces to see what your application did, such as which passages it retrieved and how long a model call took. |
| PDF parsers | A category of tools for extracting content from PDFs. pypdf and pdfplumber are examples. Scanned pages usually need OCR (Optical Character Recognition) to recover the text. |
