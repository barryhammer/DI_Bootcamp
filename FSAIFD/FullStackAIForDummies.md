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