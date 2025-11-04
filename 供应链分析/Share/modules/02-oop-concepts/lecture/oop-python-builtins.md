---
title: "OOP Concepts with Python Builtins"
subtitle: Key Concepts and Techniques
format: 
  pptx:
    reference-doc: ../../../_assets/template.pptx
  pdf:
      toc: false
      colorlinks: true
  docx:
      toc: false
      highlight-style: github
  html:
      toc: true
      toc-expand: 2
      embed-resources: true
---
<!--
# Copyright Notice
![](../../../_assets/curtin-copy-right.png)


# Acknowledge of Country
I acknowledge the traditional custodians of the land on which I work and live,
and recognise their continuing connection to land, water and community. I pay
respect to elders past, present and emerging.

![](../../../_assets/ack_country.png)


# Warning!

⚠️ **WARNING** ⚠️
This lecture contains revelations that may cause:

- Sudden exclamations of "Oh!"
- Unexpected enlightenment
- A burning desire to reexamine all your previous Python code
  
Proceed cautiously and with curiosity!

::: {.notes}
**Aim**

This slide serves as a lighthearted warning to prepare the audience for the
mind-blowing revelations about to be shared in the presentation on
object-oriented programming in Python.

**Context**

The "Warning!" slide comes early in the presentation, just after the
introductory slides like the copyright notice and acknowledgement of country. It
sets the stage for the upcoming content, which begin to explore intricacies
of object-oriented programming concepts and how they relate to Python's built-in
types and functions.

**Sudden exclamations of "Oh!"**

As the presentation progresses and the audience learns about the powerful
features of object-oriented programming in Python, they may find themselves
suddenly exclaiming "Oh!" in surprise and amazement. These moments of revelation
will be frequent as they discover how Python's built-in types and functions
leverage OOP principles behind the scenes.

**Unexpected enlightenment**

Throughout the presentation, the audience will experience flashes of unexpected
enlightenment as they gain a deeper understanding of how object-oriented
programming underpins the Python language. They will have "aha!" moments as they
realise how concepts like inheritance, polymorphism, and encapsulation are at
work in the built-in types and functions they use every day.

**A burning desire to reexamine all your previous Python code**

By the end of the presentation, the audience will likely feel a strong urge to
revisit their existing Python codebase with fresh eyes. Armed with their
newfound knowledge of object-oriented programming principles, they will want to
analyse their code to identify opportunities for refactoring and improvement,
leveraging the power of OOP to write more modular, reusable, and maintainable
code.

:::


# Choose Your Own Adventure: Pick an Intro!


:::: {.columns}

::: {.column}
Let's vote on our introduction style:

  - [The Matrix Reveal](#matrix-slide)
  - [Superhero Unmasking](#superhero-slide)
  - [Cooking Show Surprise](#cooking-slide)
  - [Mythbusters Moment](#mythbusters-slide)
  - [Spy Thriller Briefing](#spy-slide)

:::
<!--
::: {.column}
Goto **https://vote.serveur.au** to vote!

![](../../../_assets/vote.serveur.au_qrcode.png)
:::
::::

::: {.notes}

**Aim**

This slide aims to give the audience some choice over how the presentation will
begin, letting them select from different entertaining introductory styles.

**Context**

Coming after the opening administrative slides, this slide provides a fun way to
kick off the core content of the presentation. The chosen intro style will lead
into revealing the main topic of object-oriented programming in Python. The
remainder of the presentation will then explore this topic in more detail.

The bullet points link to the specific revelation style slides that follow,
allowing the presenter to seamlessly transition to the chosen style based on the
audience vote.

**[The Matrix Reveal](#matrix-slide)** If the audience votes for this style, the
big revelation will be presented in a manner reminiscent of the iconic "red
pill/blue pill" scene from the movie The Matrix. This style could involve a
dramatic, reality-bending reveal that challenges the audience's perceptions and
invites them to question their assumptions about the topic at hand.

**[Superhero Unmasking](#superhero-slide)** A superhero unmasking style
revelation would draw inspiration from classic comic book moments where a hero's
true identity is unveiled. This approach could build suspense leading up to the
revelation, emphasising the significance and potential impact of the information
about to be shared.

**[Cooking Show Surprise](#cooking-slide)** Presenting the big revelation in the
style of a cooking show surprise would involve building anticipation through a
step-by-step process, much like a chef preparing a dish. The final "dish" or
revelation would be presented with a flourish, emphasising the "wow factor" and
the transformative nature of the information.

**[Mythbusters Moment](#mythbusters-slide)** Drawing from the popular TV show
Mythbusters, this revelation style would involve a systematic, evidence-based
approach to debunking common misconceptions or myths related to the topic. The
revelation would be the culmination of this process, presenting the audience
with a definitive, fact-based conclusion.

**[Spy Thriller Briefing](#spy-slide)** A spy thriller briefing style would
treat the revelation as a secret mission briefing, building tension and
emphasising the confidential, high-stakes nature of the information. This
approach could make the audience feel like they are being let in on a secret,
increasing their engagement and investment in the topic. :::

# The Matrix Reveal {#matrix-slide}

[Imagine a dark room, green text scrolling on screens. Morpheus-like figure
addresses the audience]

What if I told you that the Python you've been using isn't what you thought it
was? That you've been living in a world of objects without realising it? 

Let me offer you two choices:

Take the blue pill, and you continue programming, believing Python is just a
simple scripting language. 

Take the red pill, and I show you how deep the object-oriented rabbit hole goes.

[Dramatic pause]

You took the red pill. Good. Now, let me show you the truth:

1. "Everything you see in Python - integers, strings, functions - is an object."
   [Visual: Code fragments morphing into 3D objects]

2. "You've been using OOP all along, Neo. Every time you called a method, you
   were sending a message to an object." [Visual: A cascade of method calls
   visualised as green rain]

3. "These built-in types... they have powers you haven't even begun to tap into.
   Methods, attributes - hidden capabilities waiting to be awakened." [Visual:
   Common Python types pulsing with energy, revealing hidden methods]

Remember, Neo, I'm only showing you the door to OOP. You're the one who has to walk through it."

[Transition back to regular lecture mode](#intro-slide)



# Superhero Unmasking {#superhero-slide}

By day, they're mild-mannered data types. But when danger calls, they reveal
their true identities as... OBJECTS!

[Imagine a comic book style backdrop, with dramatic lighting and sound effects]

"In a world where code is king, you thought you knew Python. But today, we
unmask its true identity!

[Sound effect: Dramatic thunderclap]

Citizens of Pythonville, prepare yourselves for a revelation that will shake the
very foundations of your coding universe!

[Panel 1: Silhouette of Python logo wearing a cape]

1. "By day, it may seem like a mild-mannered scripting language, but when danger
   calls... Everything in Python reveals its true identity - as an OBJECT!"
   [Visual: Python logo dramatically tears away disguise to reveal a shining 'O'
   for Object]

[Panel 2: Montage of everyday coders suddenly realising they have powers]

2. "But wait! It's not just Python with a secret identity. You, yes YOU, have
   been a superhero all along! Every time you've written a line of code, you've
   been wielding the mighty powers of Object-Oriented Programming!" [Visual:
   Shocked faces of coders as they stare at their glowing hands typing code]

[Panel 3: Various Python types bursting out of a phone booth, superhero style]

3. "And those built-in types you thought you knew? Integers, strings, lists -
   they're not just mild-mannered data types. They're super-powered objects with
   hidden abilities - methods and attributes - just waiting for you to call upon
   them!" [Visual: Int, Str, and List as superheroes, flexing to reveal hidden
   gadgets and powers]

[Final Panel: You as the hero]

"Now, it's time for you to suit up! Embrace your destiny as a Python
Object-Oriented Programming hero! Will you answer the call?"

[Transition back to regular lecture mode](#intro-slide)



# Cooking Show Surprise {#cooking-slide}

[Scene opens on a brightly lit kitchen set. A charismatic host in a chef's hat
and apron addresses the camera]

"Welcome, code chefs, to 'Pythonic Kitchen'! I'm your host, Chef Guido, and
today we're whipping up a gourmet object-oriented feast that will tantalise your
programming taste buds!

[Chef dramatically pulls back a cloth covering a table of ingredients]

Today on 'Python Chef', we'll be taking everyday ingredients like integers and
strings, and transforming them into a gourmet object-oriented feast!

1. "First, let's look at our ingredients. We have some everyday Python staples -
   integers, strings, lists. But wait! These aren't just simple data types, oh
   no! They're our secret ingredients, each one a fully-formed object just
   waiting to be transformed!" 
   [Close-up of each 'ingredient' revealing hidden method and attribute 'flavors']

2. "Now, watch closely as we combine these object ingredients. See how each one
   brings its own unique methods and attributes to our OOP dish? That's right,
   you've been cooking with objects all along without even knowing it!"
   
   [Montage of rapid-fire coding/cooking, methods being called like spices being added]

3. "And for our pièce de résistance, we'll take these built-in types and extend
   them into our own custom classes. It's like creating a signature dish from
   kitchen staples!"
   
   [Chef dramatically presents a steaming dish of code to the camera]

"Remember, aspiring code chefs, in the Pythonic Kitchen, everything is an
object, and every line of code is an opportunity for culinary coding creativity!

Bon appétit, and happy coding!"


[Transition back to regular lecture mode](#intro-slide)



# Mythbusters Moment {#mythbusters-slide}

[Scene opens with a dramatic explosion. Two hosts, dressed in safety gear, stand
in front of a whiteboard filled with Python code]

"I'm Adam."
"And I'm Jamie."
"And you're watching Pythonbusters!"

[Cue energetic theme music]

"Today on Pythonbusters, we're tackling one of the biggest myths in the Python
programming world:"

[Both hosts dramatically]: "Python isn't really object-oriented!"

Adam: "That's right, folks. Many beginner programmers believe that
object-oriented programming in Python is something you only do when you
explicitly define classes."

Jamie: "But we're here to put that myth to the test. We've set up a series of
experiments to prove once and for all that in Python, everything is an object!"

[Cut to a montage of 'experiments']

1. "Experiment #1: The Integer Identity Crisis"
   Adam: "We're going to prove that even a simple integer has a secret life as an object."
   [Visual: Adam types `type(5)` into a Python console, revealing `<class 'int'>`]
   Jamie: "Busted! Integers are actually instances of the 'int' class!"

2. "Experiment #2: The String Method Explosion"
   Jamie: "If strings are just primitive values, they shouldn't have any methods, right?"
   [Visual: Jamie types `dir("hello")` into a console, revealing a long list of methods]
   Adam: "Holy method overload, Batman! Strings are packed with object superpowers!"

3. "Experiment #3: The List Shapeshifter"
   Adam: "For our final test, we'll see if we can mutate a list using object-oriented techniques."
   [Visual: Adam types `my_list = [1, 2, 3]` followed by `my_list.append(4)`]
   Jamie: "It's alive! The list changed its state, proving it's a living, breathing object!"

[Back to the hosts]

Jamie: "Well, there you have it, folks. After rigorous testing, we can conclusively say..."

[Both hosts]: "MYTH BUSTED!"

Adam: "Turns out, you've been doing object-oriented programming in Python all along, whether you knew it or not!"

Jamie: "Remember, in Python, everything is an object. And that's no myth."

[Fade out with another dramatic explosion]

[Transition back to regular lecture mode](#intro-slide)



# Spy Thriller Briefing {#spy-slide}

[Scene opens in a dimly lit room. A figure in a trench coat stands before a
group of eager recruits. The figure speaks in hushed tones]

"Welcome, agents, to Python Intelligence Agency headquarters. I'm Agent O, and
what I'm about to tell you is highly classified. Our very understanding of the
Python world is about to change."

[Agent O presses a button, revealing a high-tech screen filled with Python code]

"Operation OOP is go. Your mission, should you choose to accept it, is to
uncover the true identity of Python's built-in types. We have reason to believe
that everything in Python... is an object."

[Gasps from the recruits]

1. "Intel suggests that even the most basic elements of Python code are leading double lives."
   [Visual: Images of integers, strings, and lists, each with a mysterious shadow behind them]
   "Your first task: Investigate these supposed 'primitive' types. Use your `type()` and `dir()` gadgets to reveal their true nature."

2. "We've intercepted coded messages indicating that these 'objects' are capable of receiving and sending their own communications."
   [Visual: A network of arrows connecting various Python types]
   "Your second task: Intercept and decode these 'method calls'. Discover what secret abilities these objects possess."

3. "Our top analysts have theorised that with the right training, these objects can be molded into powerful agents of our own design."
   [Visual: A blueprint showing a basic type evolving into a complex class]
   "Your final task: Learn to create your own specialised classes. Push these objects to their limits!"

[Agent O leans in, speaking even more quietly]

"Remember, agents, in the world of Python, nothing is as it seems. Every piece
of code you write could be an object in disguise. Trust no type, and always be
ready to explore the hidden depths of your Python environment."

[Agent O straightens up]

"This briefing will self-destruct in 5 seconds. Good luck, agents. The fate of
our understanding of Python rests in your hands."

[Dramatic music swells as the screen fades to black]

[Transition back to regular lecture mode](#intro-slide)

-->

# Introduction {#intro-slide}

- Everything in Python is an object
- OOP concepts are inherent in Python's design
- Built-in types demonstrate core OOP principles

::: {.notes}
**Aim**

This slide introduces the fundamentals of object-oriented programming in Python,
highlighting that everything in Python is an object and that core OOP principles
are built into the language.

**Context**

After an engaging introduction, this slide serves as the starting point for
exploring OOP concepts in Python. It sets the stage for discussing key OOP
principles, built-in types, and how they demonstrate these principles in action.

**Everything in Python is an object**

In Python, every value, variable, function, and data structure is an object.
This means that they all have attributes and methods associated with them, which
can be accessed using dot notation. This universal treatment of objects is a
fundamental aspect of Python's design and enables a consistent and intuitive
programming experience.

**OOP concepts are inherent in Python's design**

Python was designed with object-oriented programming in mind from the very
beginning. The language incorporates essential OOP concepts such as
encapsulation, inheritance, and polymorphism into its core structure. By
understanding how these concepts are applied to Python's built-in types, you can
gain a solid foundation for creating your own classes and objects.

**Built-in types demonstrate core OOP principles**

Python's built-in types, such as lists, dictionaries, strings, and numbers,
serve as excellent examples of how OOP principles are implemented in practice.
By examining the behaviour and characteristics of these familiar types, you can
observe encapsulation, inheritance, and polymorphism in action. This
understanding will help you recognise and apply these principles when working
with custom classes and objects.

:::

# What is Object-Oriented Programming?

- A programming paradigm based on "objects"
- Objects contain data (attributes) and code (methods)
- Promotes organisation, reusability, and modularity

::: {.notes}
**Aim**

The aim of this slide is to introduce the fundamental concept of object-oriented
programming (OOP) and its key characteristics.

**Context**

This slide follows the introduction and sets the foundation for understanding
OOP in Python. The subsequent slides will build upon this basic understanding by
exploring key OOP concepts, Python built-ins as classes, and their attributes
and methods.

**A programming paradigm based on "objects"**

Object-oriented programming is a programming paradigm that organises software
design around objects rather than functions and logic. Objects are instances of
classes, which serve as blueprints defining the data and behaviour of the
objects. This approach allows for the creation of modular and reusable code.

**Objects contain data (attributes) and code (methods)**

In OOP, objects encapsulate both data and the functions that operate on that
data. The data within an object is referred to as attributes or properties,
while the functions are called methods. This encapsulation of data and behaviour
within an object promotes a more intuitive and organised structure for the
program.

**Promotes organisation, reusability, and modularity**

OOP encourages the creation of self-contained, modular code components. By
encapsulating related data and methods within objects, the code becomes more
organised and easier to understand. Additionally, objects can be reused in
different parts of the program or even across multiple projects, saving
development time and effort. The modular nature of OOP allows for easier
maintenance, debugging, and modification of code.

:::

# Key OOP Concepts

- Encapsulation: Bundling data and methods that operate on that data
- Inheritance: Creating new classes based on existing ones
- Polymorphism: Using a single interface for different data types

::: {.notes}
**Aim**

This slide aims to introduce the key concepts of object-oriented programming
(OOP) that will be explored in more depth throughout the presentation.

**Context**

Having provided a general introduction to OOP in the previous slide, this slide
breaks down the core principles that underpin the OOP paradigm. The following
slides will relate these concepts back to Python's built-in types and functions,
demonstrating how they are applied in practice.

**Encapsulation: Bundling data and methods that operate on that data**

Encapsulation is a fundamental concept in OOP that involves combining data (attributes) and the functions that operate on that data (methods) into a single unit called a class. This bundling of related data and functions promotes a logical structure and helps to maintain the integrity of the data by controlling access to it through well-defined interfaces.

**Inheritance: Creating new classes based on existing ones**

Inheritance is an OOP mechanism that allows new classes to be based on existing
ones, inheriting their attributes and methods. This enables a hierarchical
classification of objects and promotes code reuse by allowing subclasses to
inherit and extend the functionality of their parent classes without having to
redefine common elements.

**Polymorphism: Using a single interface for different data types**

Polymorphism refers to the ability of objects belonging to different classes to
respond to the same method call or interface. This allows for flexibility and
adaptability in the design of programs, as a single piece of code can work with
multiple types of objects that share a common interface, without needing to know
the specific details of each object's class.

:::

# Python Built-ins as Classes

- Built-in types (`int`, `str`, `list`, `dict`) are classes
- Demonstrate using `type()`:
  ```python
  print(type(42))        # <class 'int'>
  print(type("hello"))   # <class 'str'>
  print(type([1, 2, 3])) # <class 'list'>
  ```

::: {.notes}
**Aim**

The aim of this slide is to demonstrate that Python's built-in types, such as
`int`, `str`, `list`, and `dict`, are actually classes themselves.

**Context**

After introducing the key concepts of object-oriented programming and before
diving into the attributes and methods of built-in types, this slide serves as a
bridge to show that OOP principles are deeply integrated into Python's core. It
sets the stage for the following slides, which will explore encapsulation,
immutability, inheritance, and polymorphism in the context of built-in types.

**Built-in types (`int`, `str`, `list`, `dict`) are classes**

Python's built-in types, which you've likely been using regularly, are
implemented as classes under the hood. This means that objects of these types
are instances of their respective classes, just like objects of custom classes
you define yourself. Understanding this concept is crucial for grasping how
object-oriented principles are applied consistently throughout Python, both in
the standard library and in user-defined classes.

**Demonstrate using `type()`:**

To illustrate that built-in types are classes, you can use the `type()`
function. When called with an object as its argument, `type()` returns the class
that the object belongs to. For example, `type(42)` will return `<class 'int'>`,
`type("hello")` will return `<class 'str'>`, `type([1, 2, 3])` will return
`<class 'list'>`, and `type({"a": 1, "b": 2})` will return `<class 'dict'>`.
This demonstrates that objects of built-in types are instances of their
corresponding classes, just like objects of custom classes.

:::

# Attributes and Methods

- Objects have attributes (data) and methods (functions)
- Example: `str` class methods (`upper()`, `lower()`, `split()`) and attributes
- Using dir() to discover attributes and methods
- Access methods using dot notation
- Example:
  ```python
  text = "Partly Cloudy"
  print(text.upper())    # PARTLY CLOUDY
  print(text.split(",")) # ['Partly', 'Cloudly']

  # Literals are objects
  "Partly Cloudy".lower()  # partly cloudy
  "Rain,Snow,Hail".split(',') # ['Rain', 'Snow', 'Hail']
  ```

::: {.notes}
**Aim**

The purpose of this slide is to introduce the concepts of attributes and methods
in Python objects, and demonstrate how to access and use them.

**Context**

Having introduced the general concepts of object-oriented programming and
Python's built-in types as classes, this slide dives deeper into the specifics
of object attributes and methods. It sets the stage for further exploration of
encapsulation, inheritance, and polymorphism in the context of built-in types.

**Objects have attributes (data) and methods (functions)**

In object-oriented programming, objects are instances of classes that
encapsulate both data (attributes) and behaviour (methods). Attributes store the
state of an object, while methods define the actions or operations that can be
performed on or by the object. This combination of data and functions within an
object is a fundamental principle of OOP.

**Example: `str` class methods (`upper()`, `lower()`, `split()`) and attributes**

The built-in `str` class in Python provides a clear example of an object with
both attributes and methods. Some commonly used methods of the `str` class
include `upper()` for converting a string to uppercase, `lower()` for converting
a string to lowercase, and `split()` for splitting a string into a list based on
a delimiter. These methods demonstrate how objects can encapsulate behaviour
related to their specific data type.

**Using dir() to discover attributes and methods**

Python provides a built-in function called `dir()` that allows you to introspect
an object and discover its available attributes and methods. By passing an
object to `dir()`, you can obtain a list of valid attribute and method names for
that object. This is a handy tool for exploring the capabilities of different
objects and classes in Python.


**Weather example: `\"Partly Cloudy\".lower()`, `\"Rain,Snow,Hail\".split(',')`**

To illustrate the usage of attributes and methods, we can consider a
weather-related example. The expression `"Partly Cloudy".lower()` demonstrates
calling the `lower()` method on a string object to convert it to lowercase.
Similarly, `"Rain,Snow,Hail".split(',')` shows how the `split()` method can be
used to split a string into a list based on a comma delimiter. These examples
showcase how methods can be used to manipulate or extract information from
objects.

**Access methods using dot notation**

In Python, you access an object's attributes and methods using dot notation. To
call a method or access an attribute, you write the object name followed by a
dot and then the method or attribute name. For example, `my_string.upper()`
calls the `upper()` method on the `my_string` object, and `my_list.append(item)`
calls the `append()` method on the `my_list` object to add an item to the list.

:::

# Encapsulation with Built-in Types

- Lists and dictionaries bundle related data
- Methods provide controlled access to data
- Example:
  ```python
  weather = {'temp': 72.5, 'condition': 'Sunny'}
  weather['humidity'] = 65
  print(weather.get('wind_speed', 'N/A'))
  ```

::: {.notes}
**Aim**

This slide aims to demonstrate how built-in Python types like lists and
dictionaries provide encapsulation by bundling related data and offering
controlled access through methods.

**Context**

Having introduced the key concepts of object-oriented programming and explored
Python's built-in types as classes, this slide focuses on one specific aspect:
encapsulation. It sets the stage for discussing other OOP principles like
inheritance and polymorphism in the context of built-in types.

**Lists and dictionaries bundle related data** 

In Python, built-in types such as lists and dictionaries serve as convenient
data structures that allow you to group related data elements together. Lists
are ordered collections of items, while dictionaries store key-value pairs. By
encapsulating data within these structures, you can organize and manage related
information effectively.

**Methods provide controlled access to data**

Built-in types in Python come with a set of predefined methods that enable
controlled access to the encapsulated data. These methods provide a way to
interact with the data stored in lists and dictionaries without directly
manipulating the internal representation. By using methods, you can perform
operations like accessing elements, modifying the collection, or retrieving
specific information while maintaining the integrity of the data structure.

:::

# Immutable vs Mutable Types

- Immutable: `int`, `float`, `str`, `tuple`
- Mutable: `list`, `dict`, `set`
- Example:
  ```python
  # Mutable
  temps = [68, 72, 75]
  temps.append(71)  # Modifies the list

  # Immutable
  coords = (40.7128, -74.0060)
  # coords[0] = 41  # Raises TypeError
  ```

::: {.notes}
**Aim**

The aim of this slide is to introduce the concepts of immutable and mutable data
types in Python, providing examples of each.

**Context**

Having covered the basics of object-oriented programming, Python built-ins as
classes, and attributes and methods, this slide builds on the concept of
encapsulation by distinguishing between immutable and mutable types. This lays
the foundation for understanding the Python object hierarchy and inheritance in
built-in types, which will be covered in subsequent slides.

**Immutable: `int`, `float`, `str`, `tuple`**

Immutable data types in Python are those whose values cannot be changed once
they are created. Examples of immutable types include integers (`int`),
floating-point numbers (`float`), strings (`str`), and tuples (`tuple`). When
you perform operations on immutable objects, a new object is created with the
updated value, leaving the original object unchanged.

**Mutable: `list`, `dict`, `set`**

Mutable data types, on the other hand, allow their values to be modified after
creation. In Python, mutable types include lists (`list`), dictionaries
(`dict`), and sets (`set`). Operations on mutable objects can directly modify
their contents without creating new objects. This means that changes made to a
mutable object will affect all references to that object.

**Example:**
To illustrate the difference between immutable and mutable types, consider the following example:

```python
a = 5
b = a
a = 6
print(b)  # Output: 5

x = [1, 2, 3]
y = x
x[0] = 4
print(y)  # Output: [4, 2, 3]
```

In the first case, `a` and `b` are initially bound to the same immutable integer
object with a value of 5. When `a` is reassigned to 6, a new integer object is
created, and `a` now refers to this new object, while `b` remains bound to the
original object with a value of 5.

In the second case, `x` and `y` are initially bound to the same mutable list
object `[1, 2, 3]`. When the first element of `x` is modified to 4, the change
is reflected in `y` as well, since both variables refer to the same mutable list
object.

:::

# The Python Object Hierarchy

- All types inherit from `object`
- Built-in types form a hierarchy
- Custom classes also inherit from `object`

```
       object
      /      \
    int      sequence
             /   |   \
           str  list  tuple
```

::: {.notes}
**Aim**

This slide aims to introduce the Python object hierarchy, showing how all types,
including built-in and custom classes, inherit from the base `object` type.

**Context**

Having covered the basics of object-oriented programming and how built-in types
in Python behave like classes, this slide dives deeper into the inheritance
relationships between types. It sets the stage for discussing inheritance,
polymorphism, and special methods in the context of built-in types.

**All types inherit from `object`**

In Python, every type, whether it's a built-in type or a custom class, inherits
from the base `object` type either directly or indirectly. This means that all
types share a common ancestor and inherit certain basic attributes and methods
from `object`. This universal inheritance is a fundamental aspect of Python's
object model.

**Built-in types form a hierarchy**

Python's built-in types, such as `int`, `float`, `str`, `list`, and `dict`, are
organised in an inheritance hierarchy. Some types directly inherit from
`object`, while others inherit from intermediate built-in types. For example,
`bool` is a subclass of `int`, and `list` and `tuple` inherit from a common base
class called `Sequence`. This hierarchy allows built-in types to inherit and
specialise behaviours.

**Custom classes also inherit from `object`**

When defining custom classes in Python, they automatically inherit from the base
`object` type, even if no explicit inheritance is specified. This means that
custom classes are part of the same object hierarchy as built-in types. They
inherit the basic attributes and methods from `object` and can override or
extend them as needed. This unified inheritance model allows custom classes to
interact seamlessly with built-in types and other objects in Python.

:::

# Inheritance in Built-in Types

- Many built-ins inherit from abstract base classes
- Example: `list`, `tuple`, `str` inherit from `Sequence`
- Demonstration:
  ```python
  from collections.abc import Sequence
  print(isinstance([1, 2, 3], Sequence))  # True
  print(isinstance("hello", Sequence))    # True
  ```

::: {.notes}
**Aim**

This slide aims to illustrate how built-in Python types inherit from abstract
base classes, providing a foundation for understanding the object hierarchy and
polymorphism.

**Context**

Having introduced the concept of built-in types as classes and discussed
attributes, methods, and encapsulation, this slide delves deeper into
inheritance within built-in types. It sets the stage for discussing polymorphism
and the Python object hierarchy in the following slides.

**Many built-ins inherit from abstract base classes**

In Python, many built-in types inherit from abstract base classes, which define
a common interface and behaviour for related types. This inheritance structure
forms the basis of the Python object hierarchy and enables polymorphism,
allowing objects of different types to be treated uniformly.

**Example: `list`, `tuple`, `str` inherit from `Sequence`**

One notable example of inheritance among built-in types is the `Sequence`
abstract base class. The commonly used types `list`, `tuple`, and `str` all
inherit from `Sequence`, which defines a set of methods and properties that
these types share, such as indexing, slicing, and iteration.

**Demonstration:**

To demonstrate the inheritance relationship, you can showcase code examples that
highlight the common methods and behaviours shared by `list`, `tuple`, and `str`
objects. For instance, you can show how indexing, slicing, and the `len()`
function work consistently across these types, emphasizing their inheritance
from the `Sequence` abstract base class.

:::

# Polymorphism with Built-in Functions

- Functions like `len()`, `str()`, `iter()` work on multiple types
- Demonstrates interface consistency
- Example:
  ```python
  print(len([1, 2, 3]))  # 3
  print(len("hello"))    # 5
  print(len({'a': 1, 'b': 2}))  # 2
  ```

::: {.notes}
**Aim**

This slide aims to introduce the concept of polymorphism in Python,
demonstrating how built-in functions can operate on multiple object types.

**Context**

Having covered inheritance and the Python object hierarchy, this slide expands
on polymorphism as a key OOP concept. It leads into examples of special methods
(dunder methods) that enable polymorphic behaviour in built-in types.

**Functions like `len()`, `str()`, `iter()` work on multiple types**

Polymorphism allows functions to accept objects of different types. Built-in
functions like `len()`, `str()`, and `iter()` exhibit polymorphic behaviour by
working on various object types. For example, `len()` can return the length of a
list, string, tuple, or dictionary. Similarly, `str()` can convert objects of
different types to their string representations.

**Demonstrates interface consistency**

Polymorphism promotes interface consistency across different object types. By
allowing functions to operate on multiple types, it provides a consistent way of
interacting with objects, regardless of their specific class. This makes code
more readable, maintainable, and extensible, as the same interface can be used
for different objects.

**Example:**

Here's an example demonstrating polymorphism with the `len()` function. In this
example, `len()` is used with different object types (list, string, dictionary),
showcasing its polymorphic nature.

:::

# Special Methods (Dunder Methods) in Built-ins

- Introduction to dunder methods
- Examples: `__len__`, `__str__`, `__iter__`, `__next__`
- How these methods are used in built-in types
- Demonstration using built-in types:


::: {.notes}
**Aim**

The purpose of this slide is to introduce special methods, also known as dunder
methods, in Python's built-in types and demonstrate how they are used.

**Context**

This slide builds upon the previous discussions of built-in types, attributes,
methods, and the Python object hierarchy. It sets the stage for exploring how
these special methods are implemented in built-in types and how they enable
certain behaviours.

**Introduction to dunder methods** 

Dunder methods, short for "double underscore" methods, are special methods in
Python that have double underscores before and after their names. These methods
allow classes to define how they behave in certain situations, such as when they
are printed, iterated over, or compared. Dunder methods are an essential part of
Python's data model and are used extensively in built-in types.

**Examples: `__len__`, `__str__`, `__iter__`, `__next__`** 

Some common dunder methods include `__len__`, which returns the length of an
object; `__str__`, which returns a string representation of an object;
`__iter__`, which returns an iterator object; and `__next__`, which returns the
next item from the iterator. These methods are implemented by various built-in
types, such as lists, strings, and dictionaries, to provide their respective
functionalities.

**How these methods are used in built-in types** 

Built-in types in Python, such as lists, strings, and dictionaries, implement
dunder methods to define their behaviour. For example, the `__len__` method
allows us to use the `len()` function on lists and strings to get their length.
The `__str__` method is used by the `print()` function to display a string
representation of an object. The `__iter__` and `__next__` methods enable
iteration over sequences like lists and strings.

**Demonstration using built-in types:** 

The slide will include examples demonstrating the usage of dunder methods with
built-in types. For instance, we can show how the `len()` function uses the
`__len__` method to return the length of a list, how the `print()` function uses
the `__str__` method to display a string representation of a float, and how we
can iterate over a string using the `__iter__` and `__next__` methods.

:::

# Using __iter__ and __next__ with a string
```python
weather = "Sunny"
weather_iter = iter(weather)
print(next(weather_iter))  # 'S'
print(next(weather_iter))  # 'u'
```

::: {.notes}
**Aim**

Demonstrate how the `__iter__` and `__next__` special methods can be used with a
string to enable iteration over its characters.

**Context**

This slide builds upon the previous examples of using special methods with
built-in types, such as `__len__` with a list and `__str__` with a float. It
showcases another pair of special methods that enable iteration, a fundamental
concept in Python. The subsequent slides will explore how these concepts relate
to the Python object hierarchy and polymorphism.

**__iter__**

The `__iter__` method is called when an object needs to be iterated over, such
as in a `for` loop. When invoked on a string, it returns an iterator object that
points to the first character of the string.

**__next__**

The `__next__` method is called on the iterator object returned by `__iter__` to
fetch the next item in the iteration. For a string, each call to `__next__`
returns the next character. When there are no more characters, it raises the
`StopIteration` exception to signal the end of iteration.

:::

# Built-ins and the Object Hierarchy

- All Python types inherit from the base `object` class
- This enables polymorphism across different types
- Example: `print()` function works with various types

::: {.notes}
**Aim**

This slide aims to introduce the concept of Python's object hierarchy and how
all built-in types inherit from the base object class, enabling polymorphism.

**Context**

After exploring key OOP concepts and seeing how Python's built-in types act as
classes, this slide delves deeper into the object hierarchy. It sets the stage
for discussing inheritance and polymorphism in built-in types, which will be
illustrated with examples in the following slides.

**All Python types inherit from the base `object` class**

Python's object model is based on a single root class called `object`. Every
built-in type, such as `int`, `float`, `str`, `list`, and `dict`, is a subclass
of `object`. This means that all objects in Python, regardless of their specific
type, share a common base and inherit certain properties and methods from the
`object` class.

**This enables polymorphism across different types**

The inheritance relationship between built-in types and the `object` class
enables polymorphism. Polymorphism allows objects of different types to be
treated as instances of a common base class. This means that functions or
methods can accept arguments of various types, as long as they inherit from a
common base class or implement a common interface. Polymorphism promotes code
reusability and flexibility.


**Example: `print()` function works with various types**

The `print()` function in Python is a great example of polymorphism in action.
It can accept arguments of different types, such as integers, floats, strings,
lists, and dictionaries. When you pass an object to `print()`, it internally
calls the object's `__str__` method to obtain a string representation of the
object. Since all built-in types inherit from `object` and implement the
`__str__` method, they can all be printed using the same `print()` function.

:::

# Polymorphism with print() function
```python
print(42)              # int
print("Sunny")         # str
print([68, 72, 75])    # list
print({'temp': 72.5})  # dict
```


# Introducing Constructors with Built-ins

- Constructors are special methods that initialise objects
- In Python, the `__init__` method serves as the constructor
- Built-in types have hidden constructors we've been using
- Creating objects is calling a constructor

::: {.notes}
**Aim**

This slide aims to introduce the concept of constructors in Python, using
built-in types as examples to demonstrate their usage and importance.

**Context**

Prior slides have covered the fundamentals of object-oriented programming (OOP)
in Python, including key concepts like attributes, methods, encapsulation, and
the Python object hierarchy. This slide builds upon that foundation by
introducing constructors, which are essential for creating and initialising
objects. Subsequent slides will delve into the specifics of invoking
constructors and explore constructor-like behaviour in built-in types.

**Constructors are special methods that initialise objects**

In object-oriented programming, constructors are special methods that are
automatically called when an object is created. Their primary purpose is to
initialise the object's attributes and perform any necessary setup tasks.
Constructors ensure that objects are properly configured and ready for use
immediately after creation.

**In Python, the `__init__` method serves as the constructor**

Python uses the `__init__` method as the constructor for classes. When a new
object is instantiated, the `__init__` method is automatically invoked, allowing
you to initialise the object's attributes and perform any required setup. The
`__init__` method takes the newly created object as its first argument
(conventionally named `self`), followed by any additional arguments needed for
initialisation.

**Built-in types have hidden constructors we've been using**

Throughout our usage of Python's built-in types, such as lists, dictionaries,
and strings, we have been implicitly using their constructors. When we create a
new list using square brackets (`[]`) or a new dictionary using curly braces
(`{}`), we are actually invoking the constructor for that specific type. These
constructors are hidden from plain sight but play a crucial role in creating and
initialising objects of built-in types.

:::


# Invoking Constructors in Python

- Constructors are called using the class name
- This process creates and initialises a new object
- Built-in types use this pattern too
Examples:
```python
# Built-in types
number = int(42)
text = str("Hello")
items = list([1, 2, 3])
```

::: {.notes}
**Aim**

The purpose of this slide is to explain how constructors are invoked in Python
and the role they play in creating and initialising new objects.

**Context**

Having introduced the concept of constructors in the context of built-in types,
this slide delves deeper into the specifics of how constructors are called in
Python. It serves as a bridge between the general concept of constructors and
their practical implementation in Python, setting the stage for further
exploration of constructor-like behaviour in built-in types.

**Constructors are called using the class name**

In Python, constructors are invoked by calling the class name followed by
parentheses. This syntax is consistent across all classes, whether they are
built-in types or user-defined classes. By using the class name, you are
essentially requesting the creation of a new instance of that particular class.

**This process creates and initialises a new object**

When a constructor is called, it triggers the creation of a new object. This
object is an instance of the class and has its own unique identity in memory.
Along with the creation of the object, the constructor also handles the
initialisation process, setting up the object's initial state and any default
values for its attributes.

**Built-in types use this pattern too**

Python's built-in types, such as lists, dictionaries, and strings, also follow
the same pattern for invoking constructors. When you create a new list using
`list()` or a new dictionary using `dict()`, you are actually calling the
constructor of the respective built-in class. This consistency in constructor
invocation across built-in types and user-defined classes is a fundamental
aspect of Python's object-oriented programming model.

:::



# Hidden `__init__` in Action

- Built-in types have hidden `__init__` methods
- These methods set up the initial state of objects

```python
# List initialisation
temperatures = [68, 72, 75]
print(f"Initial temps: {temperatures}")

# String initialisation
forecast = "Partly Cloudy"
print(f"Today's forecast: {forecast}")
```


::: {.notes}
**Aim**

This slide aims to introduce the concept of hidden `__init__` methods in
Python's built-in types and explain their purpose in initialising the state of
objects.

**Context**

The slide follows on from the discussion of constructors in Python's built-in
types. It provides specific examples of how `__init__` methods work behind the
scenes to set up the initial state of objects when they are created. The slide
serves as a bridge between the general concept of constructors and the practical
examples of list and string initialisation that follow.

**Built-in types have hidden `__init__` methods**

Python's built-in types, such as lists, strings, and dictionaries, all have
`__init__` methods that are called when a new object is created. These methods
are not visible in the same way as other methods, like `append()` for lists or
`lower()` for strings. Instead, they work behind the scenes to set up the
object's initial state. When you create a new list or string, for example, the
corresponding `__init__` method is automatically called to initialise the object
with the provided data.

**These methods set up the initial state of objects**

The primary purpose of the hidden `__init__` methods in Python's built-in types
is to set up the initial state of the objects. This includes allocating memory
for the object, initialising any internal data structures, and setting the
object's initial values based on the arguments provided when the object is
created. For instance, when you create a new list with `my_list = [1, 2, 3]`,
the list's `__init__` method is called to create a new list object and populate
it with the values 1, 2, and 3. Similarly, when you create a string with
`my_string = "hello"`, the string's `__init__` method is called to create a new
string object and set its value to "hello". 
:::


# Discovering Built-in Methods

- Use `dir()` to see available methods, including special ones
- Look for `__init__` in the output

```python
print(dir(list))  # Look for __init__ in the output
print(dir(str))   # Look for __init__ in the output
```

::: {.notes}
**Aim**

This slide aims to introduce learners to discovering built-in methods in Python
objects, including special methods like `__init__`.

**Context**

The previous slides covered built-in types, constructors, and the Python object
hierarchy. This slide builds on that foundation by showing how to explore the
methods available in built-in objects. The next slide will provide a teaser for
custom classes, which will be covered in more detail in the following lecture.

**Use `dir()` to see available methods, including special ones**

The `dir()` function is a built-in Python function that returns a list of valid
attributes and methods for a given object. By calling `dir()` on a Python
object, you can see all the available methods, including special methods (also
known as dunder methods) that start and end with double underscores. This is a
useful tool for exploring the capabilities of built-in types and discovering
methods you may not have been aware of.

**Look for `__init__` in the output**

When you use `dir()` on a Python object, you'll notice that the output includes
a special method called `__init__`. This is the constructor method for the
object, which is called when a new instance of the object is created. The
`__init__` method is responsible for initialising the object's attributes and
setting up its initial state. By recognising the presence of `__init__` in the
`dir()` output, you can identify that the object is a class that can be
instantiated.

:::

# Teaser for Custom Classes

- In the next lecture, we'll create our own classes
- We'll define custom `__init__` methods (constructors)
- This will allow us to initialise objects with specific attributes

```python
# Sneak peek at a custom class (don't explain in detail)
class WeatherStation:
    def __init__(self, location, temperature):
        self.location = location
        self.temperature = temperature
# We'll learn how to use this in the next lecture!
```


::: {.notes}
**Aim**

This slide aims to generate excitement and anticipation for the upcoming lecture
on creating custom classes in Python.

**Context**

After exploring built-in types and their object-oriented features, this slide
serves as a transition to the next lecture, which will delve into defining
custom classes. It builds upon the concepts covered in previous slides, such as
attributes, methods, and constructors, and sets the stage for applying these
concepts to user-defined classes.

**In the next lecture, we'll create our own classes**

In the upcoming lecture, we will take the knowledge gained from studying
built-in types and apply it to creating our own custom classes. This will allow
us to define objects that are specific to our program's needs, encapsulating
data and behaviour in a way that makes our code more organised and maintainable.

**We'll define custom `__init__` methods (constructors)**

As part of creating custom classes, we'll learn how to define our own `__init__`
methods, which serve as constructors for our classes. These special methods are
called when a new object is instantiated and allow us to set up the initial
state of the object. By defining custom constructors, we can ensure that our
objects are properly initialised with the necessary attributes.

**This will allow us to initialise objects with specific attributes**

By defining custom `__init__` methods, we gain the ability to initialise objects
with specific attributes. This means that when we create a new instance of a
class, we can pass in values for its attributes as arguments to the constructor.
This allows us to create objects with unique initial states, making our classes
more flexible and reusable.

:::


# Practical Exercise

- Building a simple "weather station" using dictionaries and lists
- Implementing functions to calculate average temperature, find extreme values
- Demonstrating how built-in types encapsulate data and behaviour in this context

::: {.notes}
**Aim**

The aim of this slide is to provide a practical, hands-on exercise that
reinforces the concepts of encapsulation and using built-in types in Python.

**Context**

This slide follows the theoretical discussion of encapsulation, mutable vs
immutable types, and how built-in types in Python encapsulate data and
behaviour. It precedes slides that introduce custom classes, serving as a bridge
between the theory and more advanced practical applications.

**Building a simple "weather station" using dictionaries and lists**

In this exercise, learners will create a basic "weather station" program using
Python's built-in dictionaries and lists. They will structure the data in a
meaningful way, likely with dictionaries representing different locations and
lists storing temperature readings. This hands-on approach allows learners to
apply the concepts of encapsulation and data organisation using familiar
built-in types.

**Implementing functions to calculate average temperature, find extreme values**

Learners will write functions that operate on the weather station data to
calculate useful statistics, such as the average temperature for each location
and finding the minimum and maximum temperature readings. By implementing these
functions, they will gain practical experience in accessing and manipulating the
encapsulated data within the dictionaries and lists.

**Demonstrating how built-in types encapsulate data and behaviour in this context**

Throughout the exercise, the instructor will highlight how the chosen built-in
types (dictionaries and lists) effectively encapsulate the weather station data
and provide methods and operations to interact with that data. This reinforces
the idea that encapsulation is not limited to custom classes but is a
fundamental concept that applies even when working with Python's built-in types.

:::

# Starter Code: Weather Station Example

```python
weather_station = {
    'name': 'Downtown',
    'readings': [
        {'temp': 72, 'humidity': 50, 'pressure': 1015},
        {'temp': 75, 'humidity': 60, 'pressure': 1020},
        {'temp': 68, 'humidity': 55, 'pressure': 1012},
    ]
}

def average_temperature(station):
    temps = [reading['temp'] for reading in station['readings']]
    return sum(temps) / len(temps)

def highest_humidity(station):
    return max(reading['humidity'] for reading in station['readings'])

print(f"Average temperature at {weather_station['name']}: {average_temperature(weather_station):.1f}°F")
print(f"Highest humidity recorded: {highest_humidity(weather_station)}%")
```

::: {.notes}
**Aim**

This slide provides starter code for a practical example of building a weather
station application, demonstrating how to apply the object-oriented programming
concepts covered in the presentation.

**Context**

After exploring key OOP concepts using Python's built-in types, this slide
serves as a transition to creating custom classes. It offers a glimpse into a
practical example that will be expanded upon in the following slides, showing
how to build a simple weather GUI application. 
:::

# Practical Example: Simple Weather GUI

```python
import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Weather Dashboard")
# Create and pack widgets
temp_label = tk.Label(window, text="Temperature: ")
temp_label.pack()

temp_var = tk.StringVar()
temp_entry = tk.Entry(window, textvariable=temp_var)
temp_entry.pack()

def update_temp():
    try:
        temp = float(temp_var.get())
        result_label.config(text=f"Current temperature: {temp}°F")
    except ValueError:
        result_label.config(text="Please enter a valid number")

update_button = tk.Button(window, text="Update", command=update_temp)
update_button.pack()

result_label = tk.Label(window, text="")
result_label.pack()

# Start the GUI event loop
window.mainloop()
```


::: {.notes}
**Aim**

This slide demonstrates a practical application of the concepts covered in the
presentation by showing how to create a simple weather GUI using Python.

**Context**

After introducing key OOP concepts, Python built-ins, and a sneak peek at custom
classes, this slide provides a hands-on example to reinforce the learnings. It
sets the stage for the next lecture, which will delve deeper into creating
custom classes.

**Create and pack widgets**

Here we will instantiate the necessary widget objects, such as labels, entry
fields, and buttons, to display information and accept user input in our weather
GUI. This involves calling the appropriate widget constructors with the desired
parameters and assigning the resulting objects to variables for later reference.

After creating the widgets, we need to specify their layout within the main
window. In this example, we'll use the pack geometry manager to arrange the
widgets vertically from top to bottom. The pack method is called on each widget,
specifying any additional layout options like padding or fill.

**Start the GUI event loop**

To make the GUI application interactive and responsive to user input, we need to
start the main event loop. This is typically done by calling a method like
`mainloop()` on the root window object. The event loop continuously processes
user events like mouse clicks, key presses, and window resizing. It dispatches
these events to the relevant widgets to trigger their configured callbacks and
actions. The event loop runs indefinitely until the main window is closed or the
application is terminated programmatically. Starting the event loop is the last
step after creating and laying out all the widgets.

:::

# Conclusion

- Encapsulation, inheritance, polymorphism are key OOP concepts
- Python's built-in types demonstrate OOP principles
- Understanding these concepts prepares you for custom classes

::: {.notes}
**Aim**

The slide aims to summarise the key concepts covered in the presentation and
relate them to preparing for learning about custom classes in Python.

**Context**

This is the concluding slide of the presentation, following slides that
introduced object-oriented programming concepts and demonstrated how they are
applied in Python's built-in types. The slide also previews the next topic,
custom classes, which will build upon the foundation established in this
presentation.

**Encapsulation, inheritance, polymorphism are key OOP concepts**

Encapsulation, inheritance, and polymorphism form the core principles of
object-oriented programming. Encapsulation involves bundling data and methods
within a class, hiding internal details. Inheritance allows classes to inherit
attributes and methods from parent classes, promoting code reuse and
hierarchical relationships. Polymorphism enables objects of different classes to
be treated as instances of a common parent class, facilitating flexible and
adaptable code.

**Python's built-in types demonstrate OOP principles**

Python's built-in types, such as lists, strings, and dictionaries, are
implemented as classes and exemplify object-oriented programming principles.
They encapsulate data and provide methods to interact with that data. Built-in
types also participate in inheritance relationships, with all types inheriting
from the object class. Polymorphism is evident in how functions like len() and
print() can operate on different built-in types uniformly.

**Understanding these concepts prepares you for custom classes**

By grasping encapsulation, inheritance, and polymorphism in the context of
Python's built-in types, you lay a strong foundation for defining and working
with custom classes. The concepts and patterns observed in built-in types
directly translate to creating your own classes. Understanding how built-in
types employ OOP principles equips you with the knowledge and intuition needed
to design and implement custom classes effectively. 
:::

# Next time
- Building custom classes in Python
- Refactoring the Weather Dashboard using OOP
- Introduction to class inheritance and polymorphism

::: {.notes}
**Aim**

The aim of this slide is to preview the topics that will be covered in the next
lecture on object-oriented programming in Python.

**Context**

This slide serves as a teaser for the upcoming lecture, following on from an
introduction to OOP concepts and how they are applied in Python's built-in
types. It sets the stage for a deeper exploration of creating custom classes and
applying OOP principles like inheritance and polymorphism.

**Building custom classes in Python**

In the next lecture, we'll learn how to define our own custom classes in Python.
This will involve creating class definitions, defining attributes and methods,
and instantiating objects from these classes. We'll explore the syntax and best
practices for building robust and reusable classes.

**Refactoring the Weather Dashboard using OOP**

To reinforce the concepts of custom classes, we'll revisit the Weather Dashboard
example from the previous lecture. We'll refactor the code to use custom
classes, encapsulating related data and functionality. This will demonstrate how
OOP can make our code more modular, maintainable, and easier to reason about.

**Introduction to class inheritance and polymorphism**

Building on the foundation of custom classes, we'll introduce two key OOP
principles: inheritance and polymorphism. Inheritance allows us to create
hierarchies of classes, where subclasses inherit attributes and methods from
their parent classes. Polymorphism enables us to treat objects of different
classes uniformly, as long as they share a common interface. We'll explore how
these concepts can be applied in Python to create more flexible and extensible
code.

:::