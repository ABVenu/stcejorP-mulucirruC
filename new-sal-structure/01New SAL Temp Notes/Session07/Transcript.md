0:00 - Hello everybody.

0:01 - So now we'll be looking at the concept of functions in Python.

0:13 - Basically we'll try to understand what exactly is a function.

0:17 - How do we create a function, how do we call it, and how do we actually use it in Python?

0:22 - So not just a theory part what it actually means, how do we define it, but actually usage and applications of function in Python today.

0:29 - today. So without wasting any further time, let's get started. Let me bring up my screen and adjust the video.

0:38 - I hope I'm clearly visible and audible. Then let's get started. So now we will be understanding

0:44 - what is the concept of Python, what is the concept of functions in Python and we'll get started.

0:50 - So I hope my screen is properly visible. Let me go ahead and create a new notebook. And let's call it

0:59 - functions. That's what we are learning today. So let's rename the file.

1:06 - And let's call it functions. So first of all, before we get started, like let's start to understand

1:12 - what exactly is the functions. So guys, always remember like how we have studied different concepts

1:16 - in Python, right? We have studied data shutters like list set doubles. We have studied arithmetic

1:21 - operators and other kind of operators. We have studied conditional statements, loops and so on.

1:27 - Similarly, function is also a feature, or you can say a building block of Python, where it allows us to create a block of code, which we can reuse for better code understanding.

1:45 - So let's note it down what is a function.

1:52 - Let's make the code cell as a markdown.

1:55 - So and give the first cell as a heading.

1:57 - I mean, for the first line as a heading.

2:00 - And let's make it level two actually.

2:03 - The functions are essentially building block are an essential building block.

2:22 - Okay. They enable us to write better organization of code. So it helps us to enable better organization of code. So it helps us to, they enable better organization, reuse ability, and clarity in code. So I'll take some examples with which we'll understand how do we exactly implement better organization or how is it more reusable and how does it

2:52 - include the clarity in code. So these are the various concepts that you can see the things that

2:58 - we need to remember about a function. Let's actually see how do we create a function. So in order to create a

3:03 - function, guys, we need to follow a proper syntax. What is in tax? Syntax is nothing but the way in which you

3:09 - write the code. The syntax to create a function is you always start with the keyword D.EF. Okay, D. D. Def or D. D.

3:22 - whenever you write this keyword in Python, okay, Python will understand or a kernel will understand. Okay, now you want to write a function. Awesome. Good. I'm ready. Go ahead and start writing the function. Then how do you define the function name? So whatever function name that you want to create, right? Or you want to assign, you provided something like this. You write the function name after the keyword DEA. And then you give round brackets. Round brackets tells your kernel that this is the function that you're trying to create. And then one more important thing.

3:52 - thing is it should return something. Okay? Right now we can do return pass or return nothing. Both of them are fine. Like this is also fine. I think

4:01 - I can do something like this. And this is how we define a function. So right now this function is not doing anything, but I've

4:08 - explained the syntax of creating a function. So we write DEF. We give the function name and round brackets to tell, okay, now we are creating a function.

4:17 - And colon helps kernel understand, okay, the function code now starts after colon.

4:22 - So when you hit enter, you can write the logic over here.

4:25 - So function logic can be written over here.

4:36 - And then you return once your logic is done, once you have processed the thing that you wanted to process in the function, and then you return.

4:45 - Right now I'm returning nothing or none.

4:47 - We can also return something that is important.

4:51 - Like let's say if you process something.

4:52 - you get a result, you can return the result also. Once this function is created, what do we do?

4:57 - We always try to call a function, okay? Like whenever you create a function, you try to call it to

5:03 - call it to see if it is working or not. So how do we call a function? How to call a function?

5:10 - We can do function name. So make sure this name is exactly same return over here whenever you try to call

5:18 - call the function. And you give open and close round brackets and you try to run it.

5:22 - So right now, this is not return anything because we are not doing anything, right?

5:26 - It is returning nothing.

5:28 - Let's try to return something.

5:29 - Let's say it says it returns a string saying that hello.

5:34 - Okay?

5:36 - Oops, hello.

5:37 - And now if you try to run it once again, you will see this getting returned.

5:42 - So that means this function returned something.

5:44 - And how did it return?

5:46 - It returned because we are calling the function over here.

5:49 - I hope everyone, it makes sense.

5:52 - on how to create a function in Python.

5:55 - Now, once we are clear with the concept of creating functions,

6:00 - the syntax is clear.

6:01 - Let's try to understand the various aspects regarding a function.

6:05 - Like how exactly it helps us to better organize our code or like these fancy terms that I called or labeled over here, right?

6:13 - Organization, reusability, clarity, how exactly these things are implemented.

6:18 - So for example, guys, if you want to create or write a simple logic,

6:22 - like let's say if anyone is entering your application or using your application,

6:26 - you want to greet them with a simple message.

6:29 - So you know that their name is stored in a variable, okay?

6:32 - Like you get to know that name, let's say my name is Amis, I'm typing over here.

6:36 - Now my program will know, okay, a person named Amith has started to use our application.

6:42 - And you want to create a logic to greet that person saying that, hello Amit, how are you doing,

6:47 - how are you doing today? Something like that. So we can do that using a function.

6:51 - So let's see how do that.

6:52 - we do it we'll create a function called DEF greet and then we take the input now over here

7:00 - i did not talk about the parameter like how we take inputs to our function whatever input you want to

7:06 - take to a function right you pass it inside the round bracket so over here i want to take an

7:12 - variable which will have the name of the person so let's assign that parameter name name so this is

7:17 - the parameter it could be anything not necessary name it's a variable or it's a parameter it could be

7:22 - be anything. So greet name and then we hit and enter and we say print and we say something like

7:36 - hello and then we use the name that the user gave. So hello ameth will be printed.

7:43 - Okay and then we try to call it so we will say greet and we pass the name over here. So greet

7:51 - and let's say greet someone else one more person so greet uh just an example okay

8:00 - so ameth and arnab so i don't have to write this print shipment for every user i just have to call the

8:07 - function and it will automatically greet the person so let's run it to verify that so over here you see

8:12 - it is printing hello ameth and hello arnav so i'm calling the function twice that's why it is

8:17 - printing it twice and also you will notice that i have not returned anything right

8:21 - so return is an optional statement okay always remember return is an optional statement okay always remember

8:26 - return is an optional statement it's not necessary to pass it all the time if you don't specify

8:35 - any return value it returns none by default no any okay now let's try to understand this so

8:42 - what did we achieve by creating a function over here so you will tell me sir i can write

8:47 - write print statements for hundreds of users again and again like

8:51 - why should i create a function so the this is a very simple example in the upcoming

8:57 - cells or in the upcoming minutes we will take more complicated examples where you will understand

9:02 - oh okay function can be actually used for more complicated tasks and over there it makes sense like

9:06 - you don't have to calculate it or write that logic again and again so this is what we are achieving

9:13 - we are achieving something called as code reuse ability what exactly

9:21 - does it mean so the function it allows you to write a block of code once and reuse it

9:27 - multiple times to reduce redundancy in the code okay so let me make this as a level three hidden

9:35 - so code reuseability is what we are trying to achieve over here let's take one more example now

9:41 - now how do we organize the code better right because that's the first statement that i gave

9:45 - better organization of code what what do we exactly mean by that so let's take an example for that

9:51 - now over here guys let's say you're trying to build a simple application for a toddler or for

9:56 - no sorry not a toddler but uh people who are in like six seven standard who deal with calculations of

10:05 - a like calculating area perimeter or area for square area for rectangle area of a circle right

10:11 - they try to calculate lots of lots of things so what we can do is we can create a function

10:15 - to perform that like let's say um you are given the parameter

10:21 - of a rectangle okay so we have the length a b n gt h is equal to let's say five

10:29 - centimeters and we have the width of let's say three centimeters so we know that the length and the

10:35 - width of the rectangle are this much we need to calculate the area and a perimeter so what i can do is i

10:42 - can do this multiple times like again and again for every rectangle property that i get get or i can

10:49 - create a function for that so let's create a function def and calculate area

10:58 - we take the input so we need to calculate uh the area using length and width both so we'll take

11:03 - length and width now it's not necessary that this parameter name should match with this variable

11:11 - name it could be something else as well okay so length and width and the calculation or the

11:19 - is pretty straightforward it is length times width so this is the area of a rectangle

11:27 - it is length times width will give you the area now let's say we want to calculate something else

11:33 - we want to calculate perimeter also think it's e e r i m et d err and again in order to calculate

11:42 - the parameter we need the length and the width and the width and the width and the formula for

11:49 - is twice of length plus width okay so these are the two functions which you can reuse

12:05 - for every rectangle that comes in our way in the future okay anytime you if someone asks you to

12:10 - calculate a rectangle uh area you don't have to ever write this logic again because you have written this logic in a

12:17 - function you can reuse it again and again

12:19 - and it is also properly organized now okay the formula is in a proper place so if

12:24 - something changes like let's say there is a change in formula if you miss type something you can just

12:29 - update it in one line over here and it will always work so what do i mean by that let me take an example

12:34 - so let's say we want to calculate the area so we will say print area of rectangle is so we

12:49 - can call the function using f string also right like how we access variables through

12:53 - the curly brackets we can call it through the uh this thing over here how do we do it we can do

12:59 - something like calculate underscore area area and in down brackets we pass the length and width

13:10 - so l n gt h comma w i t h and print one more time let's try to get the perimeter now

13:19 - So perimeter of the rectangle is and in curly brackets we call the calculated parameter function.

13:31 - That can get the entire thing because it's the same.

13:34 - And let's run this.

13:36 - So now if you see area of the rectangle is how much?

13:40 - Pi times 3 is 15 and twice of pi plus 3 that is 8.

13:45 - 8 times 2 is 16.

13:47 - That's what we're getting over here.

13:48 - Now let's say.

13:49 - you had to do it manually without functions what you could have done is what you like what's

13:54 - the other way of doing it is you calculate you get the length and width and for every length

13:59 - and width value you try to print this and get the result okay like let's say this for a rectangle

14:05 - one so i'll say length underscore one and width underscore one for first rectangle okay what you try

14:13 - to do is you will do over here you will do

14:19 - times width to calculate the area and over here you will do twice of length plus

14:29 - so instead of calling the function you're writing the logic manually yourself which is not a

14:35 - good practice okay so we do length plus and you do twice off and you put it inside brackets

14:49 - work but what if there are multiple rectangles that you want to deal with this is length

14:53 - one width one what if you get one more length two width two what you give three more four more

15:03 - five more so for every combination that you are getting you will have to write though write the code

15:08 - those many times and every time you'll have to write the formula again and again right and while typing

15:12 - the formula again and again you might make a mistake or you are not organizing the code better so it's a good

15:18 - good idea to put the logic or the calculation in one piece or in one place and then you call

15:24 - that place again instead of writing the logic so many times i hope everyone understands now what better

15:32 - organization of code means and how do we achieve it so this is called us uh what what are we

15:37 - achieving over here we are achieving improved code organization

15:48 - okay so that's how we achieve this i hope everyone is now clear with the concept

15:54 - of better organization of code and reusability now let's take a couple of more examples

15:58 - and see what are the other advantages of using a function

16:05 - so now let's try to see that

16:18 - How can we enable something called as abstraction?

16:23 - So a very important property or advantage of using functions.

16:28 - So it helps us achieve or it enables abstraction, just creating the spelling, right?

16:39 - Okay, but exactly subtraction. So it allows or the functions can hide complexion.

16:48 - complex implementation details and provide simple interface for users.

17:01 - What do I mean by this? Let's take one example. So let's say there is a very complex mechanism or a very complex logic to send an email. Like for example, you want to send an email. So you give the input something like send an email. So you give the input something like send an email.

17:16 - an email to let's say me amit at the rate masai dot com okay you want to send an email

17:30 - to this particular person with subject line something like subject being hello so over here this is a very

17:39 - complex task right sending an email now i know sending an email through you are you can log into the

17:44 - console and type it and do it but sending it

17:46 - to a program or writing a Python program to write to send that email is a pretty

17:52 - complex logic now you don't want to explain or expose that logic to every user who is

17:57 - interacting like everyone who wants to send an email they don't need to know how exactly this thing

18:02 - works they can just send say the message saying that send a message to so-and-so person with a

18:08 - subject so-and-so or hello this could be a very simple way or an simple example of abstraction

18:16 - okay so now let's see how do we implement this so let's create a simple function

18:23 - d ef and we call it send underscore email and we pass couple of parameters we say the recipient email

18:32 - address like where or whom do you want to send the email to and pass the subject to us so we can

18:38 - take multiple parameters to a function i hope you can see that over here so we are getting the recipient

18:43 - email address the subject and the message

18:46 - like what message you want to put in that particular subject or put in that particular

18:52 - email so over here we can write the complex logic to send an email and then you finally

19:02 - confirm at the end saying that print and say email sent to recipient

19:16 - with subject and message.

19:28 - and message.

19:32 - Like this.

19:38 - And then you try to call the function send underscore email and you say,

19:44 - send this.

19:45 - ameth adverate messai.com

19:50 - comma the subject could be something like hello and the message could be like hello and the message

19:57 - could be like how are you doing today okay so it automatically assigns okay the first

20:08 - thing that is passed inside the parameters goes into your recipient because that's the

20:11 - first parameter in your function the second parameter in your function the second parameter in your function

20:15 - in your function is subject line so subject goes into the second parameter and this

20:19 - thing how are you doing today is the third parameter that is message it goes over here let's try to

20:25 - run this okay message is not defined did i type a wrong message discuss spelling let's correct it

20:35 - and run again so now it is able to send the email like it is saying email send a typo

20:45 - fully to recipient so ameth masai or amit ad direct masai with subject hello and message

20:57 - how are you doing today so over here i have not written the complex logic like you can write a very

21:02 - complex logic to send the email but the user who is going to access this function they won't understand

21:07 - right for them it is just like you uh call this function pass so and so parameters your email will be sent

21:14 - so they don't have to worry about what the complex logic is or what the complex mechanism

21:19 - is behind sending a message they are just concerned okay i can call this function pass

21:24 - so answer parameters my job will be done that is the advantage of abstraction the users who are

21:31 - interacting with your application or who are using our application they don't have to

21:36 - understand because their job is not to understand that right like they have to just access

21:41 - your application use it and get the job there like for example

21:44 - i hope everyone use this instagram now do you guys understand the logic behind

21:48 - instagram how does it work how does it recommend post how does it suggest reels how does

21:53 - it calculate likes comments where does it organize all of them no right we are simple users we just

21:58 - try to scroll through it and try to see okay who's what has posted how many likes are there how

22:03 - many comments are there what real i'm getting those are the things that i'm concerned about

22:08 - and not the technical things okay so that's the advantage that we can achieve using abstraction

22:14 - functions i hope everyone has understood the concept of abstraction now

22:24 - if yes then let's go ahead and look at one last example or application of function

22:29 - which is called as modularity so functions support modularity in our code

22:37 - modularity what exactly is modularity so modularity or functions enable

22:49 - modular programming so what is modular programming it's a way or a method of writing

22:54 - code where different parts of a program program

23:07 - are handled or are handled by different functions. Okay, this is especially useful in large projects. So, for

23:35 - example guys you have a very complex project or you have a very difficult or huge project

23:40 - that you are working on and that project is supposed to perform lots of things like it is supposed to

23:46 - first take the input data it is supposed to process the data like let's say calculate few things out

23:52 - of the data and then display the result in output okay so i'm i'm simplifying it like let's say these are

24:04 - three things that your application instead of creating a monolithic application

24:09 - what is a monolithic application monolithic application is a type of application where all the things

24:14 - happen in one place in one program or in one function you try to achieve everything now what's the advantage

24:22 - you keep everything in one place but then if something breaks or if something goes wrong it is very

24:28 - difficult to troubleshoot and let me one second just

24:34 - some water yes so as i was saying if you create a monolithic application where

24:48 - everything is showed in one place the advantages you can organize or you can not organize you can

24:55 - actually see everything in one go but then if you look at complicated projects right over there you have

25:01 - programs written in tens and thousands of lines imagine looking

25:04 - at a code with 10 000 lines of code imagine looking at a program with 10 000

25:08 - lines of code and those may say if someone is asking you to troubleshoot something we

25:12 - at line 3,578 you have made an error and have to correct it do you imagine how difficult of that

25:19 - job would be to troubleshooting such an application with so many lines of code so that's where

25:26 - functions comes into place we can break the huge program into smaller smaller functions and then we can

25:32 - can organize it better and we can make the code modular. Modular meaning every part

25:39 - or every goal or logic can be grouped together in one function and it can be processed in one

25:47 - code. So let's take a look at that in this example that we were discussing. So over here let's say we

25:53 - have a function to take input from the data or input from the users. We will create input

25:58 - underscore data what this function is supposed to do it is supposed to take input from

26:03 - the user so it say it gets the user underscore input like this and it gets

26:08 - input where it says enter a number okay this is this is the user input now once we

26:22 - it has taken the input it is also going to calculate or it is not calculate it is

26:28 - also going to identify what is the type of the input so input type how do we get the type

26:35 - or how do we get the type of the data or the variable we type the word type and then we pass the user

26:41 - input variable and finally it returns both the things now a function can return multiple things okay

26:51 - it can return multiple variables in one go you don't have to return just one thing at a time if you want to return

26:56 - just one thing at a time if you want to return to if you want to return to or more than

27:00 - two objects at the last we can use tuples or list to do that so i over here i'm using tuples

27:07 - so let's pass user input first and the second thing that this is going to return is the input type

27:12 - so what was the type of the input that we received now my job is to process the number or the input

27:20 - that i'm getting from the user so if you notice it is a number right then i'll have to type

27:26 - it so let's first run this and verify this so we'll call input underscore data

27:34 - and since this function is going to return to two things let's store both the things so

27:38 - first thing it is returning the number and then the data type of the number so data type is

27:44 - equal to this is how we store two things on the left side we specify which thing will be saved

27:50 - where so user input is coming first so we specify we specify number over here because this

27:56 - is the number and then the data type is returned second so we mentioned that over here okay so let's

28:02 - run this it will take the user input let's say the number is five and one thing i forgot let's

28:11 - print this to see what the output is so we can do something like user or you entered this number this number

28:26 - and its data type is data type, let's run it one more time.

28:39 - So 5, 65 is also fine. Enter. So it says you entered 65 and its data type is of type STR, which means string.

28:50 - Now since I'm taking a number as an input, I want to make sure it is in number format, right, integer format. So I'll have to

28:55 - have to typecast it. Let's update the code, INT, and then put it inside round brackets and

29:02 - run it once again. Now if I pass 5, it says that you entered the number 5 and its data type is

29:09 - of type integer. So now we have done the first function correctly. We have taken the input data and we are

29:15 - returning both the things in the end over here. Okay. Now once we have the input data,

29:21 - let's try to create another function which will process this data. So we will call it

29:25 - process underscore data and this will take a number something like this.

29:37 - Or it does a very simple processing job so nothing complicated. Return number

29:43 - square. So number double star 2 which will square. And then finally it

29:52 - let's call this to see if it is returning the correct square.

29:55 - or not. So let's do process underscore data. In round brackets, we will pass the number.

30:05 - So what was the number? The number we got from the previous function, NUM. And since this is going

30:11 - to return a number, which is square. So let's store it. So we will call this as result is

30:18 - equals to this. And we will do print result. Run let's turn it one more time. So let's say the number is

30:25 - what? Pi. And it says it gives me the print statement your number is pi and it's

30:32 - data type as integer and it is giving me the square of that number in the last line. Okay. So this is

30:38 - what process data is doing. Now instead of printing it just like this, let's create one more function

30:44 - to display the output properly. So D.E.F will call it output result.

30:55 - Output result. And over here, we pass the result that we got from the previous function.

31:04 - And then we do print F string and we say square of the number is.

31:17 - And what is a square? It is a result that will be passed. Okay. So instead of print, we will call this output result.

31:24 - and I think we should be good. So run right once again. Five, enter. And it says you entered the number five and then it returns the square of the number. Okay. So let me actually get this or put this. I think this is fine. So this is how we achieve modularity. Like we have broken down the three parts or three things this code was doing or this program was doing into smaller, smaller segments. And

31:54 - And then we have displayed the output like this over here.

31:58 - I hope everyone is now clear with the concept of modularity and functions.

32:04 - Let's go back to the slide.

32:24 - your way and we'll connect on the other side.

32:54 - Thank you.

33:24 - I hope you're not facing any difficulties with the questions.

33:54 - Thank you.

34:24 - Thank you.

34:54 - Thank you.

35:24 - Thank you.

35:54 - Thank you.

36:24 - I see most of you are done.

36:38 - Let's give it.

36:40 - Let's give it another minute for everyone to finish.

36:54 - Okay. I see that all of you are not done with the questions.

37:13 - I see that all of you are now done with the questions. So I hope you were able to solve the questions properly. And you were able to learn something.

37:24 - from the function stuff.

0:00 - Okay. So as you guys have already seen, that we'll be now talking about the applications of functions. We have studied what functions are, what are the need for functions. Now we'll be talking about the applications. So without wasting any further time, let's get started. Let me bring up my screen. And I hope you guys are able to see me clearly as well now. So let's go ahead and create.

0:30 - a new notebook for this particular topic where we can call this notebook as applications of functions.

0:37 - We'll be talking about some real life applications where we can use functions.

0:42 - So applications are functions.

0:48 - Okay. So let me talk about like we already know what functions are.

0:55 - Really life applications. Let me give you some examples that we all can

1:00 - delete with. So I hope everyone has used this tool which greets you, right? Like I think it could

1:08 - be chat GPT or it could be some other kind of tools. Whenever you log into it, like even Facebook,

1:14 - you should do it back in the day. I don't know how long, like how many if you have used Facebook

1:18 - at that time. So if you used to log into Facebook in the morning, it used to say good morning.

1:25 - If you used to log into the afternoon, it should say good afternoon. And if you logged it in the

1:30 - evening, it used to say good evening. So how was Facebook or the application smart enough to understand, okay, I'm logging in the morning? So I have to greet good morning. So basically they had achieved this, they have achieved this magic or you can say greeting power using code. So let's see how we can do that. So we'll create a simple function to greet the user based on time. So we'll call it greet underscore user.

2:00 - And this function will not take anything as an input because we just have to greet it.

2:04 - We just have to greet based on the time. So we will greet the user, like we'll create the function greet user.

2:10 - It won't take any parameters. Let's code the function. So we will set the current tower by default to

2:17 - pi. I'm sorry, current hour by default to zero. Like like now let's say let's keep it to one, like take one.

2:26 - What exactly this is this current tower? So if you understand,

2:30 - the logic behind greeting right how does it work if the time is less than 12 like we are

2:35 - considering a 24 hour format so if the time is less than 12 that means afternoon has not happened

2:42 - afternoon at 12 in the in the in the afternoon or when the hour's clock goes to 12 right so if the

2:49 - the current hour or current hour is less than 12 that means they have to wish good morning if the current

2:56 - R is between 12 to 18. That means between 12 o'clock to 6 p.m. That means we have to

3:08 - wish good afternoon. And after 6 we have to wish good evening. So let's code it out. So we will say

3:14 - if current R is less than 12. That means afternoon has not happened yet. So we will say return.

3:26 - and the text will say good morning.

3:39 - And then we'll give the second condition.

3:42 - Elif. If the current hour is less than 18, that means it hasn't been been 6 o'clock yet or 6 p.m.

3:53 - yet. So we will return good afternoon. And finally, if both of these conditions do not match, we will say, else, return.

4:15 - Good evening. Okay. Now, now, this current tower, we are hard coding, we are hard coding it to one.

4:23 - There are functions or modules in Python with which you can get the current hour.

4:27 - Like right now, what's the time right now? If you want to get the hour, we can do that using the

4:31 - modules. I'm not introducing them yet. I'm not introducing those modules yet. I'll be introducing

4:40 - them in the upcoming lectures, don't mind. So let's continue. We were discussing on the current

4:48 - hour. So let's try to run this. So we will enter and say,

4:53 - 8 underscore user and run this. So it says good morning. Why? Because current hour is set to 1. That means it is less than 12. Let's update it. Let's say the current hour is now 70. That means it's 5 p.m. It is saying good afternoon. Perfect. If it is let's say 19, that means it is 7 p.m in the evening. It says good evening. So based on these current hour, it is going to fetch the current. It is going to fetch the correct greeting message.

5:23 - I hope everyone, now you're able to relate how do we use functions for real life applications.

5:29 - Okay. If there are any questions, please put it in chat or else we'll go ahead to the next question.

5:36 - So let's take one more example. Over here, we will be making the life simple for, let's say, people who are difficult or who find it difficult to calculate things in the mind related to tax or related to GSTs.

5:53 - So for example, if you are purchasing something and the price of that product excluding taxes is 400 or 500 rupees.

6:02 - And like let's say recently what we have seen is the tax rates has been revised, right, like the GST rates.

6:09 - So let's say for a product that you are purchasing for 500, there is 18% GST that we have to pay.

6:16 - So what will be the price after GST? We can calculate that using a function.

6:21 - So let's say calculate underscore total price and we pass the base amount or the amount without tax that we have, comma, the tax rate that is applicable for that particular product, okay?

6:41 - So, enter, and we will return like this is how we calculated.

6:48 - So it is amount plus amount into the tax rate.

6:58 - Okay, let's calculate this.

7:00 - So let's say if we are purchasing something for 500 rupees, that's my amount.

7:07 - And the tax rate is around 18%.

7:10 - 18% GST have to pay on that particular product.

7:13 - Now, I cannot type 18% like this over here.

7:16 - 18% is written as 0%.

7:18 - 0.18. And when you run this, we can put it inside a fancy print statement also.

7:27 - So print F string and call this function inside the F string like this.

7:33 - Close the F string, close the F string, close the print statement.

7:35 - And before the calling, before calling the function, we'll say the total bill amount is

7:43 - rupees, so when, so, whatever.

7:48 - it is returned. So 500 rupees for at 18% GSTs will be your total price or total MRP or total amount will be around 590 rupees. What if the GST is different? Let's say if it is 5%. So 0.05, now the MRP will be around 525. So you have to pay 25 rupees tax on a 500 rupees product because the GST is 5%. Okay, very simple. Again, like very practical. We see how many

8:17 - smart, what do you call it,

8:20 - cafes or you can see restaurants

8:22 - they use this kind of applications in our

8:23 - PC also, right? So this is how they are doing

8:26 - it actually. I hope this makes sense.

8:29 - And there are no questions in this.

8:32 - If you have, please go ahead.

8:36 - And then, now let's try to look at the concept

8:39 - or one more example on

8:41 - how do we calculate prime numbers?

8:44 - So, GEF.

8:47 - Like, we will check whether the number is prime or not.

8:50 - So prime.

8:53 - But before we do, before we do that, can you guys tell me how many of you know what, what is the idea of a prime number?

8:59 - Like, how do we actually know whether a number is prime or not?

9:04 - Do you understand the concept of prime?

9:07 - Okay.

9:07 - So the concept is something like if a number is divisible by itself.

9:15 - Like, let's say if the number is seven.

9:17 - If the number is divisible by itself and one, that means it is a prime number.

9:22 - Like it should not go in any other numbers table.

9:26 - Okay, or it should not be divisible by any other number.

9:29 - Like, for example, if you talk about seven, seven is divisible by one.

9:34 - It is not divisible by two.

9:36 - It is not divisible by three.

9:38 - It is not divisible by four.

9:40 - It is not divisible by five.

9:42 - It is not divisible by six as well.

9:44 - So seven is only divisible by one.

9:47 - and itself. That means it is a prime number. Okay, a quick revision to prime numbers.

9:52 - If we have to talk about six, six is divisible by one. It is also divisible by two.

9:58 - Divisible by two, two so divide two times. So I can divide six by two. I can divide six by three also.

10:04 - So that means it is not a prime number because it is getting divided by other numbers as well apart from itself.

10:11 - That means this is a, this is six is not a prime number. So we'll write a function to calculate this because it's a very important.

10:17 - question from interviews perspective.

10:19 - A lot of times you will get a question saying that write a function to calculate prime number or to check whether the number is prime or not.

10:25 - So we will take the input as a number, whatever number we want to calculate for.

10:29 - And then we will try to apply the conditions.

10:32 - So first first check that we need to make sure that we do is numbers that are less than two.

10:46 - are not prime, meaning if, one second, so if a number, like, let's say, negative numbers that we talk about or one or two, these are.

11:16 - If let's say we have the number is less than or equals to 1, we will say that the number is, we'll say print and we will say number is, we'll say, number, that's not inside, is not a prime number.

11:44 - That's the first step that we need to make sure that we do.

11:46 - So, okay, so I think the idea over here is the numbers that are less than or equal to one, not two, are not prime numbers.

12:01 - Because the definition for prime number says that the number has to be exactly divisible by two factors.

12:07 - One, that is by the number one and by itself.

12:10 - So technically one is not having two divisible or numbers, right?

12:15 - it is only having one factor. That's why one is not a prime number. So we are checking if the number is less than or equal to one. So if it is true, like if it is one or less than one, that means it is not a prime number, straight away we are discarding that logic. Now let's try to look at the other logic or what are the other possible scenarios. So simple formula to calculate if the number is prime or not is to check until it's square root. So for example, for I in race,

12:45 - Now, we are not going to start from 1 because we want to check if it is getting divided by any other number or not.

12:51 - So 2 will start because if we check from 1, it will automatically get divided by every time it will be getting divided by 1.

12:59 - So no need to check from 1. We will check from 2 till it's square root.

13:04 - So square root, how do we get the square root of a number? We say number times, sorry, not times, number raise 2 or number exponent 0.5.

13:15 - So anything rest to 0.5 will give you the square root of that number.

13:19 - And let's convert this into an integer form.

13:22 - Because we cannot go, like if you take the square root for let's say 20, it might not be a rational number, right?

13:29 - It might not be an integer number.

13:31 - We can only iterate through integers numbers.

13:35 - Like we can only pass integer numbers inside range.

13:38 - So let's convert this into integer number.

13:41 - And we will say plus 1.

13:44 - So we will check till one number after that because range is exclusive of the last index.

13:53 - If you say range 2, 3, it will not consider 3.

13:56 - We have to take 3 also in this calculation.

13:57 - So that's why we are taking plus 1.

14:00 - And finally, we are checking if number is divisible by I.

14:05 - That means if number divided by I gives me a zero result, the remainder of the division operation is 0.

14:12 - That means it was successfully divided.

14:14 - by that number.

14:16 - So we will say that this number is, or instead of return, we can do print, print, number is not a prime number.

14:36 - Why?

14:36 - Because you know, right, it is getting divided by a number from this range.

14:43 - Is not a number.

14:44 - prime number. Now, what if it is not getting divided by any of the prime numbers?

14:49 - Or if it is not not getting divided by any of the numbers from this range, then we will see

14:54 - that, like if it did not go inside this loop, then we will finally say print and we will say

15:02 - number is a prime number. I see a flaw in this logic. Let's run it and verify that. I'll just

15:13 - double check the one mistake we have made. Let's correct it. So let's take the input

15:20 - from the user. We will say num is equals to integer of input. And we will say enter a number.

15:35 - And the user will give in the number. And we will finally call this thing, call the number or call the

15:41 - function is prime. And we will pass the number that the user has entered and run this.

15:50 - So print, print, print. Where did we make a mistake? Line 8. Let me enable line 8.

15:59 - Line 8 may, it says the closing bracket is not there. Awesome. Let's see. So if I want to check

16:06 - for number 17, it says it is a prime number. Awesome.

16:11 - Very good. Let's try for a number like 10. Now I think this is where it will make a mistake. I'll tell you what is going wrong. So technically number 10 is not a prime number, right? Because it is getting divided by 2 and 5. So apart from 1 and 10. So that means it has more than 2 divisor or divisible numbers. So in that case, it is saying it is not a prime number. It goes over here and prints this. And then it come outside of the low.

16:41 - and it is going to print the last statement also. So instead of doing it like this, we can return the output,

16:49 - return the X string instead of printing. Because what happens if you return the function ends over there. Like if you return,

16:58 - the function ends in the situation and it doesn't go forward. Same case over here, we will return instead of print.

17:05 - So what is the advantage? It will not go to the next line as soon as it reaches the return statement.

17:11 - It will return or it will reach the return statement if the condition is satisfied.

17:18 - So don't worry, not all the returns will be called in one iteration.

17:22 - It will either call this return or this return or this return based on the condition.

17:27 - So if the condition is getting satisfied for this particular condition, number is less than equals to 1.

17:32 - So this value over uncurkka, it will return it.

17:35 - If this condition is getting satisfied, it will return and end it over here.

17:39 - If this not is not getting satisfied, then it will go to this condition and return it.

17:44 - So let's try for 10 once again.

17:48 - And now I think it should work properly.

17:50 - So it says 10 is not a prime number and we're getting the quotes.

17:54 - To remove the quotes, we can put the print shipment over here.

17:59 - 10 and run again.

18:01 - So 10 is not a prime number and we have avoided the mistake of that print.

18:07 - I hope everyone.

18:09 - one was able to understand the concept or of prime numbers.

18:15 - How do we check prime numbers using code?

18:19 - Now one last example I want to take before we wrap up applications of function.

18:27 - A little bit more complicated example, we'll try to build a simple bank application using functions.

18:33 - So one of the most practical examples that you will see being used for functions, which is that.

18:39 - So if once everyone is clear, you can try with other numbers also.

18:43 - If you want, you can rerun and try with other numbers, it will work.

18:46 - Once you're done, bring back your focus to the next example that we're going to create or that we're going to look at.

18:54 - We'll be creating a simple bank application.

19:04 - Okay. I didn't intend to run it.

19:07 - Okay. So we'll be creating.

19:09 - a simple bank application where it will be allowing users to perform operations like

19:13 - adding cash or depositing cash, withdrawing cash and checking the balance of their account.

19:19 - So we will start with a global variable. Now what is this concept of a global variable? A variable

19:25 - a variable which is not part of any local function. It is part of the main program is called as a global

19:38 - variable. I'll tell you the difference. So this balance variable that we are creating

19:43 - is a global variable we are initializing it to zero. Okay. So what is this? It is a global

19:53 - variable to store account balance. And if you divide, if you define a function, like let's say,

20:03 - if we define a function called as deposit money or deposit money.

20:08 - amount and inside this we create a function called as let's say name of the account

20:14 - holder so this name function like we'll give a sample name amit this name not function this

20:21 - name variable will be called as a local variable to this function because it is defined within the scope

20:26 - of a function okay so this is called as a local variable this is called as a global variable now

20:32 - let's go ahead so as i mentioned that we'll be allowing users to create uh to

20:38 - deposit money to withdraw money and to check the balance so let's create the function to deposit

20:43 - money so what this will do is we will first initialize the global variable called as balance we are

20:49 - saying that please refer to this global variable balance whenever we are going to refer balance in this

20:54 - function so global balance and then we are checking if amount is greater than zero so if someone

21:02 - is trying to deposit a deposit money obviously it has to be greater than zero right they cannot deposit negative

21:07 - money so if the amount value is greater than zero what do we do we say balance

21:14 - plus equals to amount so what this will do it will add the existing balance to the amount

21:20 - and save it into the into the balance variables and we'll give a final confirmation message also

21:25 - saying that print rupees amount so whatever amount they were trying to deposit

21:37 - fully okay this is how the deposit logic will work now let's give the else condition

21:44 - like if someone is trying to give a negative amount as a balance so we will say print

21:49 - and we will say deposit amount must be positive you cannot deposit negative money right so

21:59 - this is the logic for depositing money let's try to run this function to see if it is working properly

22:04 - so deposit and we will say 10 rupees so run this so it says 10

22:12 - reposited successfully let's check the balance variable now how much do we have left in

22:17 - balance the balance also as 10 okay i hope everyone understood how do we create the deposit

22:23 - function now let's create the other functions so let's create one function to withdraw money

22:28 - and we will say withdraw amount and we will say we will again initialize the global

22:36 - variable balance because it has to again work on the same balance it cannot work on a local balance

22:41 - variable so global balance and then we will say if now while while depositing it was simple we can

22:48 - just check if it is positive or negative but while withdrawing we need to check a couple of more things

22:53 - also we need to first check if the amount that they are trying to deposit is

22:58 - greater than balance like if they are if they have 10 rupees left in the balance and if they're

23:02 - trying to withdraw 15 rupees that means it is not allowed right we should not say that we should

23:07 - not allow that so we will say print in sufficient balance simple check right if the amount is

23:21 - greater than balance then don't allow them to withdraw the money because it is insufficient balance

23:28 - and then let's check the other conditions so elif amount is less than or equals to zero

23:38 - so what if they are trying to withdraw negative money that means it will actually add into the balance

23:43 - right so this they should also be they should also not be allowed we can say withdraw money

23:50 - or withdraw amount should be

23:58 - positive or a better word would be must be positive must be positive and then the last

24:07 - condition if these two conditions are satisfied then we'll go to the else condition and we will say

24:11 - balance minus equals amount and we'll get the confirmation message saying that

24:20 - rupees amount withdrawn

24:28 - successfully okay let's verify this so enter oops

24:38 - this enter enter and we will say withdraw so we know that 10 rupees is left in the balance

24:45 - we will try to withdraw 12 rupees let's see what happens it throws an error in sufficient balance

24:50 - you're not supposed to withdraw you you're not allowed to withdraw well you can only withdraw maximum

24:55 - 10 let's try minus 12 which says withdraw amount should be positive very good

25:01 - and finally let's try to withdraw two rupees oh what happened so did we actually we are

25:09 - initializing my bad so when we are running this cell again right it is getting

25:12 - initialized as zero so whatever balance we had 10 rupees it got deducted or it became zero so

25:18 - let's first deposit 10 rupees and then withdraw two rupees so now it says deposit 10

25:25 - rupees deposited successfully and 2 rupees withdrawn successfully we can check the balance again

25:31 - so check balance and it has 8 rupees left now perfect so now let's go ahead and create the final

25:37 - function to check the balance so DEF check underscore balance and we can say now over here we don't

25:48 - have to apply any checks we can just return the balance amount so rupees

25:55 - balance or let's put it something like this your current balance is rupees balance

26:08 - something like this okay let's run this and let's call the three functions once again so

26:14 - deposit ten rupees with draw two rupees and then rupees and then check

26:25 - balance run so now it says you have deposited 10 rupees you have withdrawn

26:33 - two rupees and your your current balance is 8 rupees okay I hope everyone was able to

26:39 - to code this on your own in your systems and you're not getting any errors

26:49 - let's go back to the slides then

26:55 - and it's time for you guys to now go ahead and try to solve couple of

27:06 - questions on your own you will be presented with some cup with some mcq questions and with a few

27:12 - coding questions please go ahead and get started

27:25 - I don't know

27:55 - You know

28:25 - I'm

28:55 - I'm

29:25 - I'm

29:55 - I'm

30:25 - I'm

30:55 - I'm

31:25 - I'm

31:55 - I'm

31:57 - Thank you.

32:27 - once you guys are done with the MCQ questions you can go ahead and try to solve the coding questions

32:57 - Thank you.

33:27 - Thank you.

33:57 - Thank you.

34:27 - Thank you.

34:57 - Thank you.

35:27 - Thank you.

35:57 - Thank you

36:27 - Okay, I see a lot of you are done.

36:37 - Let's give it a few more seconds for everyone to complete.

36:57 - Thank you.

37:27 - Okay, I see that most of you, all of you are now done.

37:35 - We can see that the MCQs and coding questions are done.

37:40 - So I hope you were able to solve them and you were able to learn something valuable from this.

0:00 - Okay, everybody.

0:08 - So now we'll be starting with the concept of arguments and keyword arguments in functions.

0:14 - We have already seen what functions are, we have created some functions based on parameters

0:19 - and some functions to solve real life problems.

0:22 - Now let's try to understand what are, what's the difference between arguments and parameters,

0:28 - what's the difference between arguments and keyword

0:30 - arguments in this section.

0:32 - So let's go ahead and let's get started.

0:33 - Let me bring up my screen and adjust the video.

0:40 - Oops, I think it should be better now.

0:44 - Perfect.

0:46 - So it's awesome.

0:49 - So now we'll be talking about what exactly are arguments

0:52 - and keyword arguments and what are parameters.

0:55 - So I hope everyone remembers, like whenever we want to try to create a function

1:00 - give the function name as this and whatever parameters we want to pass we try to pass it

1:07 - inside the round brackets right we can do pass as well like we'll create the function logic

1:13 - later on so we can give pass like this so if we want to pass any parameter we should do

1:22 - something like this like let's say param underscore 1 comma param underscore 2 comma param

1:29 - underscore 3 if we wanted to have three are three parameters for the given

1:34 - function then we could do something like this these are called as parameters which which are

1:40 - nothing but input to the function that we are creating now where does argument and keyword

1:46 - argument fall or like how are they related to this so let's quickly create a note for that

1:53 - so what are

1:59 - and keyword or kw args so what exactly are these the full form for args is arguments and for kw

2:13 - args is keyword arguments what exactly are these so arguments or args like the way we

2:22 - write it in code is like this we type star and then we write a rgs okay this is

2:29 - written in the code what exactly these are so these help you or these allow allows you

2:39 - to pass a variable number of positional arguments

2:49 - to the function now this is the most important thing that you want to remember or that you should remember or

2:57 - that you should remember from arguments these are called as positional arguments and

3:02 - it can be variable in number that means it is not pre-decided like i gave you the example right

3:07 - where we were creating parameters over there there were fixed three parameters in arguments we

3:12 - can have one three five it could be variable and it could be updated while you call the function okay

3:20 - so don't worry we'll see practical examples and it will be more clear so the arguments one more thing to remember

3:26 - the arguments are received as a tuple okay in the data or in the

3:39 - the code so now let's see what key w arcs are or keyword arcs are the the way we write

3:50 - keyword arcs is like this we put double star before keyword arcs so that's why it is like this what are

3:56 - What are keyword arguments? It allows you to pass a variable number of keyword

4:10 - arguments to a function. So what is the difference? These are position positional

4:22 - these are positional arguments. These are keyword arguments. The common factor

4:26 - factor is they both are variable so they can be of varying length okay and then

4:34 - the arguments are received as a dictionary okay so these are the pointers that I want

4:49 - everyone to remember about arcs and keyword keywords or kW arcs let's see how do we use

4:56 - use them in practical so we create a function DEF and we want to sum numbers or we want to

5:04 - add numbers now we don't know how many numbers are going to be passed okay like i can do it in the

5:12 - either this way i can say parameters params uh and we can say param one param two param three we can do that

5:20 - if we know that okay every time i'll get five numbers and i need to add them but what if the count is

5:26 - going to change in one case i'll i'll pass four numbers in some cases i'll pass three numbers

5:32 - in some cases i'll pass seven numbers so i don't have a fixed number of parameters to pass in that case

5:37 - i can use arguments so it is written as this star arbs and then we can add them or we can access

5:46 - them something like this so star arcs will basically tell that i'm going to receive a variable number

5:52 - of position arguments and then i can do print

5:56 - of now since i'm trying to add them so i'll say sum of args a rg s let's try to run this so i'll do uh

6:10 - numbers and in one case i'll pass let's say numbers like one comma two comma three and i pass one more time or i create

6:26 - where i'll pass dynamic like i'll pass more than that so let's say in this case i pass

6:32 - four comma five comma six comma seven comma eight let's run this so if you see it is printing both the

6:40 - numbers like over here it is adding all the numbers that are passed and which is six three plus two

6:47 - plus one is six and in second case it is adding all the numbers which is four five six seven eight

6:51 - which is thirty let's try to print the arcs let's see how they are looking

6:56 - so a r g s so if you see it is passing a tuple of one two three and in second

7:02 - iteration it is passing a tuple of four five six seven eight this is how arguments are passed

7:08 - in a particular function now let's see how keyword arguments works so de f we will say

7:16 - sample k w a rgs uh like a sample function to understand how keyword arguments work so in keyword

7:24 - arguments we define it by saying double star so kw a rg s keyword arcs colon enter and over

7:35 - here let's print the kw arcs whatever we are going to get and then we will do some processing

7:41 - later on so let's call the sample kw arcs so the difference between this and arguments is over here

7:51 - we need to pass it in key value pairs that's why the name is key

7:54 - keyword arguments we are going to give a keyword for every argument so let's say the first

7:59 - keyword is i'm going to say name of the person i'm passing some random parameters like let's say

8:06 - the name of the person is ameth that person's age is let's say around 26 and then let's say the

8:18 - city that this person lives in is mangalore

8:24 - okay so let's run this now you see what is happening this keyword argument whatever

8:33 - i was passing over here right it was dynamically allotted to keyword arguments and from there

8:39 - i have fetched the name like it is creating a dictionary for that name ameth age 26 and city

8:46 - banglore if you closely observe it is also retaining the data types it retained that age was a number

8:52 - value or a digits value so it is stored like that

8:54 - whereas ameth and banglor are string values so they are saved like that okay so basically

9:02 - keyword argument it collects all the keyword arguments into a dictionary that we have seen over here

9:07 - it is stored in curly brackets that means it's a dictionary and the function iterates to the

9:12 - dictionary and prints each key value pair so let's update the function now instead of printing it like

9:17 - this i'll do for key comma value

9:24 - in kw args dot items we will go to the next line and we will print f string

9:40 - t colon value let's run it once again so let's give us space as well and run it again so now we're

9:51 - getting the details printed in proper manner

9:54 - so this is how we pass keyword arguments to a particular function now you might be

10:00 - asking sir what is the use of this why are we creating this why can't we have standard parameters

10:04 - so that's a good question let's take some examples to understand where these keyword arguments

10:10 - or arguments could be useful so in cases where you uh want to greet users like for example let's

10:17 - create a function greet underscore users and over here we have a standard greeting

10:24 - message okay for every user we have the greeting message and then the number of users

10:31 - could change like let's say in one situation i want to greet 10 users in one situation i want to get only

10:37 - three users so i will keep the user names in arguments so that it could be variable or

10:44 - varying number of arguments and in keyword arguments we can have their details like let's say

10:50 - more information about the guests that we want to greet so let's see

10:54 - we will do for name in arguments we will print f string and we will say greeting like

11:07 - whatever greeting message that will be passed space or comma the name of the person so name as

11:14 - i mentioned we'll be passing the dynamic number of names in keywords in arguments and then

11:19 - this is done now next thing is we will print

11:24 - additional details to be followed and something like this and then uh let's do for

11:44 - key comma value in kw args dot items ever colon will print the

11:57 - p and value and value pairs so key and value and value

12:06 - let's greet the user users so we will say greet underscore

12:14 - users and we will say i want to greet them by the message hello so i want to greet

12:22 - hello to who all i want to greet hello to let's say raoul i want to greet hello to let's say

12:31 - arjun and their details are i know that their age is let's say 28 and the city or the location that they

12:42 - belong to is let's say Delhi and now i want to greet another set of

12:51 - users like let's say these people are from a different location so or maybe i want to greet

12:59 - them in a local language namaste to who all to let's say for me ameth for let's say

13:12 - and these people's age are what let's say these guys are 27 year old and the location that

13:20 - they belong to is oh let's go back okay let's run this greet users okay greet users okay

13:35 - my mistake the function name was not matching so now if you see it is printing hello rhaul hello

13:41 - version and their additional details are these two and then it is printing

13:46 - namaste amat namaste row it and their additional details are these this is how keyword arguments

13:52 - or arguments and keyword arguments can be used to take on additional questions or additional

14:00 - parameters like dynamic number of parameters now let's go back to the slides

14:11 - and it's time for you guys to now go ahead and try to solve a couple of questions

14:22 - and a few coding challenges please go ahead and get started

14:41 - I don't know

15:11 - You know

15:41 - Thank you.

16:11 - Thank you.

16:41 - Thank you.

17:11 - Thank you.

17:41 - Thank you.

18:11 - Thank you.

18:41 - Yes, guys, once you are done with the MCQ questions, please go ahead and try to solve the coding questions.

19:11 - Thank you.

19:41 - Thank you.

20:11 - Thank you.

20:41 - Thank you.

21:11 - Thank you.

21:41 - Thank you.

22:11 - Thank you

22:41 - Thank you.

23:11 - Okay, I hope like I see most of you are done solving the questions, but a few of you are still solving. Let's give it another minute for everyone to complete.

23:41 - Thank you.

24:11 - Okay. Now I see that all of you are all of you are done.

24:41 - and the concept is clear.