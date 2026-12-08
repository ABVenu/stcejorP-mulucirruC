0:00 - Okay. So as you guys have already seen that we'll be starting with the concept of Lambda

0:12 - functions now. So without wasting any further time, let's get started.

0:17 - Here on the screen, check up the video. Perfect. So we'll be creating a new notebook.

0:26 - Let's call this notebook as lambda.

0:30 - functions i know i haven't given any introduction brief introduction about lambda we'll be doing that

0:38 - so let's call this notebook as lambda functions save this and let's get started so because you might

0:48 - be wondering sir what is lambda functions we have been studying functions until now how come

0:54 - you're calling something as lambda function what is a lambda function so let's actually note it down

0:58 - I have a very good definition for you guys to understand the concept of lambda functions.

1:03 - Let's note it down. What are lambda functions and the definition that I have noted on for you guys says that

1:15 - a lambda function in Python is a small anonymous,

1:28 - I hope everyone understands the meaning of the word anonymous.

1:32 - Anonymous, A-N-O-N-Y-M-O-U-S.

1:37 - Anonymous function. Anonymous meaning a function that doesn't have any name or anonymous basically means someone or something that doesn't have any name.

1:44 - There's a small anonymous function defined with the lambda keyword, L-A-M-B-D-D-A.

1:56 - Lambda keyword.

1:58 - it can take any number of arguments but has only only one

2:14 - only one expression which is evaluated

2:27 - and returned.

2:32 - So guys, we can say it's like a light version of functions.

2:36 - We have been studying functions until now.

2:38 - We used to do DEF, function, name, and blah, blah, blah, blah.

2:42 - That's how we used to create functions.

2:44 - So what are lambda functions?

2:46 - In a very simple one-word explanation, it's a light version of functions

2:51 - where we can create small and anonymous function.

2:55 - That means we can create functions which doesn't create functions which doesn't

2:57 - have any name or which doesn't have any definition.

3:01 - So we don't do DEF lambda.

3:03 - It's a different way of creating a Lambda function.

3:05 - But keep in mind, it's a small and anonymous function.

3:09 - It can take any number of arguments.

3:11 - So as we have seen what arguments are, it can take n number of arguments,

3:15 - but has only one expression. What is an expression we'll see in the upcoming

3:19 - minutes, don't worry.

3:21 - And what does that expression do? It can evaluate that expression and it can be returned.

3:26 - be returned. So that's what lambda functions are. Let's see the syntax of a lambda function.

3:32 - So the syntax for a lambda function looks something like this. We do L-A-M-B-DA-a-L-L-A-L-A-L-A-L-A-L-A-L-A-L-A.

3:39 - We pass the argument that we want to pass into the lambda function, and then we can have the expression written on the right-hand side.

3:47 - So expression could be any logic that you want to perform with the arguments will be written on the right-hand side.

3:53 - Now, I don't think I can run this.

3:55 - Okay, it did run and it created a Lambda function with arguments.

4:01 - Let me change arguments to let's say X. So it created a Lambda function argument with X.

4:07 - Now expression is what expression is the logic that Lambda function performs.

4:11 - So we'll be doing that in the next few minutes.

4:13 - Now before we start talking all about Lambda functions, how do we create it, how do we manage it, how do we updated?

4:19 - Let's take a step back and try to understand why do we actually need Lambda functions.

4:24 - So why do we need Lambda functions?

4:29 - Like everything was going good until now, right?

4:31 - We were able to create functions, we were able to solve problems with functions.

4:34 - Why do we need Lambda function?

4:36 - So there are two or three main reasons for that.

4:39 - The first one is conciseless.

4:42 - So whenever you want to create a function which ends in one line, like you create something like D-E-F and then you square the number.

4:54 - and return it. So that's a very simple function,

4:57 - logic, which doesn't need a dedicated function or a normal function.

5:01 - We can do that using lambda.

5:03 - So if our lambdas are defined in a single line making them compact.

5:20 - So always remember, lambda will not be a multi-line function.

5:24 - It will always end in one line.

5:26 - So it is very compact and concise.

5:28 - Second advantage or usage of Lambda.

5:31 - Inline use.

5:34 - What do you mean by inline use?

5:36 - So it means that it is useful for short throwaway functions

5:50 - especially

5:54 - as arguments to higher order functions like map filter and sorted.

6:13 - This iska meaning like how do I explain map filter and sorted?

6:18 - We haven't discussed these functions yet.

6:20 - These are another you like these are utility

6:24 - functions provided by Python.

6:26 - So we'll be seeing those in the upcoming

6:28 - minutes or you can say in some time.

6:33 - But right now I won't touch up on this inline use.

6:36 - So to keep it short and simple,

6:38 - we can create Lambda functions which are very short

6:42 - and throwaway functions.

6:43 - Throwaway functions meaning you don't want to save this function anywhere.

6:46 - It's just like you can use it and throw it.

6:49 - That's it.

6:50 - Aik bar use here and then you discard it.

6:53 - So you don't want to actually see it.

6:54 - save it and you don't want to actually expand on the logic whatever you have written.

7:01 - That's the second advantage.

7:03 - Third advantage is readability.

7:06 - Now, Lambda functions, although it may look complicated

7:09 - when compared to normal functions when reading,

7:12 - but it is considered simple because for simple operations,

7:17 - Lambs can improve

7:23 - readability by keeping the code compact.

7:32 - So we'll take examples, we'll compare normal functions versus lambda functions, which one looks good,

7:37 - which one looks compact, we will see that in the upcoming cells.

7:41 - So don't worry, let's get started then.

7:43 - So let's see how do we create a very basic lambda function.

7:46 - Like let's say if I want to create a simple lambda function to add a number,

7:52 - a number to a standard number.

7:54 - So something like, let's say this is a basic lambda function,

8:01 - and what does it do?

8:05 - This function adds 10 to any number.

8:12 - So for example, you're dealing with a list of numbers and you want to add 10 to all of them.

8:18 - You can create a function for that.

8:20 - You can run a loop like 4i in number.

8:22 - and then I plus 10, you can save it like that,

8:25 - but it can be done in a more simpler way using lambda.

8:29 - Let's see how we can do it.

8:30 - So we'll do add underscore 10.

8:32 - This is where we are actually assigning the lambda function.

8:36 - So lambda and then we take the argument.

8:39 - So the argument that I'm taking is X and then X plus 10.

8:44 - So what I'm doing, I'm taking the argument X and I'm adding 10 to it.

8:49 - So let's see how do we call it?

8:50 - We can do print.

8:52 - and we can do add underscore 10 in round brackets we can pass the argument so let's say my

8:59 - argument or the number that I want to pass is five and I can run this so you see it added 10 to the

9:05 - number that I wanted to that that I passed like five it automatically added 10 and

9:09 - return the term so it's a very simple way like if we wanted to do it using DEF

9:14 - functions also normal functions that could have been possible you can do DEF

9:18 - add 10 in round brackets you will pass X and then return X plus 10 so it will

9:22 - take two lines of code, like let's do it parallelly, DEF add underscore, I'll say 10 like this, add 10.

9:31 - You take the input X and you return X plus 10.

9:37 - Both will perform the exact same thing.

9:39 - You will do print add underscore 10 and in round buckets you will do five.

9:45 - So both are giving us the same result, but the advantage of using lambda is I can create the entire function in just one line.

9:52 - So these simple operations or these simple functions or simple logics that we want to create using normal functions can be taken care of by using lambda functions.

10:03 - I hope everyone understands now. How does a lambda function work? How do we create it?

10:10 - Now once we have understood it, let's try to take a step further and understand how do we create a lambda function with multiple arguments.

10:18 - So we will try to create.

10:22 - lambda functions with multiple arguments.

10:35 - Okay? Let's say the function that we create is called as, we assign it to a variable called as multiply

10:42 - and we do lambda, LAMBDA, X comma, so we are taking two arguments, X comma, y, and what we are doing, we are

10:51 - returning multiplication of the two numbers, X multiplied by Y. So we can do print,

10:59 - multiply, and in down buckets, we can do 2, 3. So it returns 6. That means we have multiplied 2 and 3.

11:09 - So don't you think it's a more compact way or concise way of creating multiplication? The simple

11:15 - functions, one line functions, like the same thing we could have achieved using this guy,

11:21 - normal functions in two to three lines, but over here we were able to do it using just one line of code.

11:29 - I hope everyone is following what Lambda functions are.

11:33 - Now, let's go ahead and try to take a little bit more complicated example of Lambda functions.

11:39 - So Lambda functions make as what we can do is apart from this is we can combine them with other utility functions.

11:45 - Like we have map, filter and sorted. I will talk about map and filter in the upcoming

11:50 - minutes, not right now, but let's take an example on sorted, because sorted is a simple function.

11:55 - So using sorted with lambda functions. Okay? So what exactly are we trying to do over here?

12:10 - We are trying to sort a list of tuples by the

12:20 - second value. Now it's a little bit complicated example. I'll try to break it down into a simple one.

12:26 - Let's see. So for example, let me first introduce what the sorted function does. Let's say if we have a list

12:32 - which looks something like this. Okay. It has elements 1.3, 7, 2, 4, 6.6. And then we save it to a

12:46 - variable called as L1. So we can do sorted.

12:50 - in round brackets L1 and run this. So it is going to sort the list for me.

12:56 - 1, 2, 3, 4, 6, 7. I forgot to pass, I forgot to pass by what's happening.

13:05 - Something like this. So 1, 3, 4, 5, 6, 7, we first pass the odd numbers and then the even numbers,

13:11 - but it was smart enough to sort it properly. So using the sorted function, we will try to create

13:16 - or we'll try to combine the lambda function. Now let's see.

13:19 - So in this L1 or this sorted function, what does it do?

13:23 - It takes an iterable as an input.

13:26 - How did I get this suggestion or how did I get the documentation?

13:30 - So you do, you go inside the round brackets of the function that you want to read the documentation for and press shift a tab from your keyboard.

13:39 - So when you press shift tab, right, it will open the documentation for that particular function.

13:42 - It says it can take iterable as an input and then key could be none reverse by default.

13:49 - is false. So that means by default, it will do an ascending sort for you. But if you said

13:54 - reverse to true, it will do a descending sort. Okay. What does it do? It returns a new list containing

14:00 - all the items from the iterable in an ascending order. A custom key function can be supplied to

14:05 - customize. The rest of the things are not that important. Let's try to sort. Sorted a tuple. Let's say the tuple is

14:15 - 3.1. 3.2.1. So sorted returns a list. Keep in mind. Keep this in mind. Okay.

14:25 - Sorted will not return a tuple if you input a tappel. If you always returns a list. And then this list

14:31 - will have the sorted information. Now, what if we have a dictionary that needs to be sorted.

14:38 - For example, we have D1 is equals to. We have keys as name of the people.

14:45 - So let's say Amit, he has a score of 95.

14:48 - Okay. And then we have, let's say, what else?

14:54 - We can have, let's say, Rahul, another student who has a score of, let's say, 85.

15:04 - And then we have, let's say, another student whose name is Arjun, who has a score of 80, comma.

15:13 - And then let's say we have, let's say, we have.

15:15 - someone called as varad okay and this guy has a score of 98 what we need to do is we need to

15:26 - do is we need to sort this dictionary by the score of the people so the scores which are from highest

15:34 - to lowest that means what are name should be on the first position in the dictionary then we should

15:40 - have amit then raoul and then arjun if i directly try to do sorted right if i

15:45 - I directly try to apply sorted on D1. It will by default sort on the names. So if you see it is

15:55 - sorting on the ascending order of the name, Amit, Arjun, Rahul and Varad. Okay, it doesn't work directly

16:01 - that way. We can take help of lambda and sorted to combine and do it for us. So what we can do is we can

16:09 - actually convert this dictionary into excuse me okay so yeah as i was saying that we can

16:22 - break this dictionary into a list of tuples and we'll try to sort that out okay we'll try to sort

16:28 - then so how do we do it we can do or we can create a list so let's say if you want to convert this

16:35 - d1 into that right we can do uh we can do uh we will say we will say

16:39 - what list or we can say students is equals to we will say list in round brackets we will say

16:52 - d1 dot items let's see what this returns and then we will print students so this returns a list

17:03 - of tuples for every student or for every particular uh a student like umit and

17:09 - his score, Rahul and his score in a couple, Arjun and his score in a double. We can sort this

17:15 - using the lambda and the sorted function. Let's see how it is done. So what we can do is we can do

17:21 - is we can do something like sorted. In round brackets, we will pass the students dictionary

17:32 - that students, did I get the spelling right? Students,

17:39 - now we have to pass key like how this is supposed to be sorted like what is supposed to be considered

17:46 - so we will say key is equals to lambda x colon x square bracket one now what exactly does this

17:56 - do so let's run this so it is sorting the list based on the first element so what did we do over here

18:09 - sir what magic did you apply you'll ask so it's actually not magic what we are doing is if you

18:14 - look at the documentation for sorted by default it doesn't have any key value set or the key

18:21 - parameter is not set it is set to none but if you specify a key parameter like on which parameter

18:26 - do you want to sort it so we are saying that sorted on the first position so if you do like if i do

18:34 - this thing over here what is x x x is your individual tuples that are being passed

18:39 - Arjun, Rahul, Amit, these tuples are the individual tuples that are being passed and we are

18:45 - saying that use the first element from the tuple to sort it. What's the first element from the

18:50 - tuple? Let's see. So if I do students or let's say this is my tuple and if I do square bracket one

19:00 - after this tuple it returns 80. That means for every tuple that is being passed into sorted, we are

19:07 - saying that use the first element to

19:09 - sort it, that is 80. At 0th element, we have the name of the student, Arjun. So we are saying

19:16 - don't sort it using the first element, sort it using the second element. And that this is how we can

19:21 - do this. I hope the concept of lambas is clear to everyone now. Let's go ahead and try to take a little

19:31 - bit more complex example. So now this time, we will be creating a power function. So what is this

19:39 - this, it will help us calculate the power of at any particular order. So how does it work?

19:46 - We do, we say function to create a power function. What does it, what will it do? So we will

19:56 - say something like power underscore function is equals to lambda of n. So whatever the user

20:05 - will be passing, it will be stored in n. And then there is another lambda.

20:09 - Okay, a lambda inside a lambda. So that's why this is called, this is a complex example.

20:14 - X colon X star star, what we are doing over here. So we are saying, or we are creating a function

20:22 - inside the function and we are trying to call it. So let's see, this power function can now be

20:28 - used to pass any, to create a function of any particular power. Let's see. So create a square.

20:39 - and a cube function using the power function. Okay? So we do something

20:50 - like square is equal to power function. In round brackets we pass two. This will create the

20:59 - or this will be the square function. And then we do cube is equal to power function. And in round brackets,

21:09 - brackets will pass three. Now let's call the functions. Let's call the lambas.

21:17 - What do we do? We say print and we say f-string. Square of four is. We call the square function. So square of four, and then we print one more thing. We print one more thing. We print.

21:39 - cube of three is and we call the cube function. And then we pass three over here. Let's run this. So it is calculating the square of four, which is 16 and the cube of 3 with is 27. Let's understand how did it actually do this. So guys always remember, over here we have a function inside a function. So it will take two arguments. Now, whatever is being passed in the power function.

22:09 - bracket is getting assigned to n. And this is also returning this particular function, which is lambda x.

22:16 - So whenever you pass something after giving a round bracket of square, right, it will be passed to x. So we are saying

22:22 - 4 to the power 2. That means the meaning of these two lines, like line number may enable line numbers. The meaning of line number 5 and the meaning of line number 9 is 4 is getting assigned to x.

22:39 - and 2 is getting assigned to n. Why is that? You might ask. So the outer lambda takes the argument N and returns another lambda. It returns like basically it returns. This is the expression, right? The lambda returns an expression. So this is the expression that it is returning. And whatever is passed inside the round brackets of power function will go over here. So we pass 2. That means 2 is getting assigned in the square kha n lambda function.

23:09 - And when you pass square round brackets 4, that 4 will get assigned to x. And what we are doing, we are doing 4 to the power 2. That means 4 square. This returns the square of 4.

23:21 - Similarly, let's take a look at the example for cube. What we have done in power function, we have passed 3. So that means N is assigned to 3.

23:31 - And when you pass cube round bracket 3, x is getting assigned to 3. So 3 raise to 3 is nothing but 3 cube.

23:39 - which is 27. So this was a little bit more complicated example.

23:45 - And we can dynamically create any power function that we want. If you want to create a power

23:50 - function for let's say raise to 4. So raise to 4, we can do power function.

24:00 - And we can pass 4. Okay. Res to 5, power function 5. So any order of exponent that you want to

24:07 - calculate, you can do it using this power function.

24:09 - That's the advantage of using lambdas. If this would have been done using death, like using your normal functions, this would have taken a lot, many lines and the code would have been very difficult to read also.

24:22 - Okay. So let me actually give the explanation for what we have done over here or else you will forget it after a day or two when you look at the code again.

24:30 - So what exactly we have done? Let's make it as a markdown.

24:34 - Over here, the

24:39 - lambda takes an argument n and returns another another lambda function and returns another lambda function that raises or that squares like whatever power you pass, right?

25:01 - that raises its argument x to the power of n.

25:10 - So whenever you initialize square, it will always have the power of n set to 2.

25:15 - N will always be 2.

25:16 - Whenever you call the Q function, the power of n or the value of n will always be set to 3.

25:22 - So that was one thing.

25:23 - And then second thing to remember, you can dynamically.

25:31 - create functions like square, cube, etc.

25:41 - using the power function now.

25:43 - Okay?

25:43 - So let me actually.

25:49 - I hope everyone has now understood the concept of lambas.

25:57 - Now let's try to look at the concept.

25:59 - Now let's try to look at the concept.

26:01 - understand when should we use a lambda function over the power function, sorry,

26:08 - lambda function over the normal function.

26:11 - So let's make this code as a markdown.

26:17 - When to use lambda versus normal?

26:31 - function versus normal functions.

26:36 - The point number one to note is reuse ability.

26:44 - What does it see?

26:45 - It says that if the function will be reused, okay?

26:52 - If the function will be reused, if the function will be reused multiple times, or is complex.

27:01 - okay is complex a normal function is better in this case so for example if you have a very

27:16 - complex logic that you cannot accommodate in one line or you have to process it in

27:20 - multiple lines then in that case it is better to use a normal function over a

27:27 - lambda function because it provides more

27:31 - control, you can break down the logic into simple, simple multi-line steps and then achieve it.

27:36 - And it also helps normal functions have an advantage of maintainability.

27:42 - Like you can maintain the functions in a better way by documenting it by adding information or by

27:48 - adding comments into the functions in this scenario. Okay. Whereas second, the second point is

27:56 - that documentation. So documentation, what is?

28:01 - As it say, normal function can have a dock string.

28:08 - So doc string is an assignment or a research topic for you guys.

28:12 - I want you to read or understand what dock string is after the class and try to understand the

28:20 - meaning of doc string.

28:20 - Basically, in simple words, it is the explanation block for a particular code, making them easier.

28:31 - to document and comment okay so like let's say for example i have a function which is

28:40 - DEF function name and i take input as x i do perform some logic like i perform

28:48 - x is equals to x plus 10 for example okay i can say that i am adding 10 to the

29:01 - value of x and then after that i can do something more i can square x now

29:10 - squaring x so i can do x is equal to or multiply i think x is equals to x times times two so whatever

29:22 - things that you are doing right and if you do it in multiline you get the advantage or a better control

29:28 - over there okay

29:31 - So this, this was all about lambda versus normal functions.

29:39 - Now, key differences to note from this exercise, like what are the key takeaways from here?

29:44 - So, key differences in lambda versus normal functions.

30:01 - but limited to single expressions okay we cannot have multiple calculation logic in lambda only one logic can be applied on the arguments. Normal function are more versatile and can include multiple statements.

30:31 - or calculation logics, statements, error handling, very important thing, like try,

30:39 - accept, block, you can apply properly in normal functions and documentation, okay?

30:50 - These are the key differences between lambda and normal function. Now, to conclude, always remember guys, use lambda

30:57 - functions for short and simple operations, especially when

31:01 - especially when passing functions to the, especially when you want to

31:07 - pass or keep the logic simple and you want to pass that parameter to some other sorted function or some other

31:12 - function. And then use normal functions when the logic is more complex and you want to reuse the code

31:18 - very often, then go for the normal functions. I hope everyone undershoot the concept of lambda and

31:27 - normal functions. Now let's go back to the slide.

31:31 - Okay. Now it's time for you guys to apply the concept that you learned on Lambda and normal functions. Please go ahead. You'll be presented with some MCQ questions and try to solve them.

31:51 - NCQ plus coding questions, okay? Please go ahead and try to solve it.

32:01 - Thank you.

32:31 - Thank you.

33:01 - Thank you.

33:31 - Thank you.

34:01 - Thank you.

34:31 - Thank you.

35:01 - Thank you

35:31 - Yes, guys, once you're done with the MCQ questions, please, please,

35:38 - and try to solve the coding questions.

36:08 - Thank you.

36:38 - Thank you.

37:08 - Thank you.

37:38 - Thank you

38:08 - Thank you

38:38 - I hope.

38:42 - I hope you have made

38:45 - I hope you have made progress.

39:08 - Thank you

39:38 - I see

39:45 - I see a lot of you have done

39:49 - I are done solving the questions are done solving the questions.

40:07 - the questions. But a few of you are still doing it. Let's give it another minute for everyone to complete.

40:37 - Thank you.

41:07 - Thank you.

41:37 - Okay, I see that most of you have completed the tasks now.

41:47 - I hope you are able to solve all the questions and you are clear with the concept of Lambda functions.

0:00 - Okay, everybody. Now we'll be looking at the concept of map functions, what map functions are,

0:13 - how do they work, and how do we actually use them. So without wasting any further time,

0:20 - let's get started. Now, I have created a new notebook for map functions in the same folder

0:29 - where you were looking on. Let me adjust the video. Let's get started then. So what exactly are map

0:35 - function? You'll be like, sir, every day you're taking a new type of function. So it is like that

0:42 - we'll be learning different types of functions. Like we have studied the normal function. We studied

0:48 - the lambda function. Now we'll be taking a look at the map functions. So let's see what

0:53 - exactly map functions are. Let's make the first code cell as markdown to note that down.

0:59 - What is a map function? So the definition says that the map function applies a given function. So actually, it's like a function that applies a function to every item in an iterable.

1:29 - or maybe it is a typo. Every item on an iterable.

1:37 - It an iterable. Example, iterable could be list, tuple, and so on. And it returns a map object.

1:53 - What's a map object? Map object is again an iteratoratorator itself.

1:59 - So it's an iterator. Let's run this and see how do we create a map function. So the

2:07 - syntax for creating a map function is something like we say map mab. And in round brackets,

2:15 - we pass the function that we want to apply to some logic that you want to apply on the iterable

2:21 - that you want to apply it on. Okay? So iterable or iterator. I think iterable will be the right word. So

2:29 - So map function on the iterable. There could be multiple iterables as well. We can have one. We can have two. We can have many. Okay. So this is how a map function is created. Let's run this. And let's actually try to create the first map function. So let's say we have some numbers to start with. Okay. Numbers is equal to. We have a list. We have let's say one comma two, comma three, comma four.

2:59 - What we want to do is we want to square every number that is present in the list.

3:05 - Okay. So we can use a map function for this. We can say map. And in round brackets, we can say

3:11 - lambda. So we are using the lambda function in combination to map right. A previously I had mentioned that when we were studying lambda functions, I told you when map and filter comes into a picture, I'll talk about them how we can combine the two.

3:25 - So we are creating a lambda function where we take X as the

3:29 - argument and we multiply x by itself or we raise the power of x to two comma numbers. So whatever

3:37 - numbers are present, right? This is the expression or this is the function that we are applying.

3:42 - And this is our iterable. It table is what the list of numbers. So let's run this. So it returns a

3:48 - map object. This is what I was talking about. It doesn't directly give you the result. We need to

3:53 - convert this. So this is a very advantageous thing or you can say a key property of map.

3:59 - It is a lazy executioner, guys. It doesn't always execute the logic. Like it, it remembers. It's like, okay, you told me that I have to apply this on this. I will do it, but not right now. When you need it, I'll do it. It's like that. It's not like it will actively do the job. It will do it when you ask it to do it. So over here, we are initializing the map function. How do we ask it to do it? We say that convert this to a list. Give me the list and then it.

4:29 - It will be like, okay, okay. Now you need a list, so I'll convert it. So that's how we convert it. So we apply or like it returns an iterable object or it returns a map object which can be accessed using iterators like list. Okay. So if you apply list on the map object, it will be like okay. Now you need the results. I won't do any more procrastination. I'll directly solve it and give you the result. And until the time you ask it for the results, it will not do it. Okay. That's why

4:59 - it's a lazy executioner. So we have squared 1, 1ca square is 1, 2 square is 4, 3 square is 9 and 4 square is 16.

5:07 - I hope everyone you understood the concept of map function. Now, we have used map functions previously as well.

5:16 - Like when we take a user input, right? Like let's say we have, we want to take this list from the user. So we say input. So we say input underscore list is equal to, we

5:29 - say input and we ask the user to pass the list. Enter a list of numbers separated by space.

5:42 - Okay, so that's how the user can enter a list. Let's get it and see what do we have. So the user says

5:49 - one space, two, space three, space four, space five. For example, that's our input list. So we have the data saved like this. It's a string, by the way.

5:59 - Okay. It's not a list right now. It's just a string. What we can do is we can apply a dot split on it. So what dot split will do? It will by default split on the spaces. If you don't specify any separator, right? Like what do you want to split it on? It will split on the spaces. If there are commas, like if you say separated by comma, then you can do a split on comma in the split function. That's how we can specify that. Okay. Let's run it and see.

6:29 - So run, I'll say one, comma, space two, comma, space three, comma, space four, comma space five.

6:36 - Enter. And let's see what do we have an input list? So we have a list of one, two, three, four, the elements separated properly.

6:47 - So that's how we apply the split. Let me undo the changes. Let's make it on space itself. Let's run it one again.

6:55 - Once again, one space, two, three, space four, space five.

6:59 - Enter. Oops. One space, two, three, space, four, space five. Enter. And then run the next cell. So we have the same output. So the separator got changed. So we updated the split function accordingly. Now, every element in this list is of type string, right? We don't want it to be of type string. We want it to be of type integer. That's where a map function comes in. And it can help us map or update every.

7:29 - string value to integer value. How can we do that? We can apply a map. So I say map, map what, map this thing, the entire thing that's there inside the round bucket. This is my iterable. Okay, this is the part that needs to be applied on. What I need to apply. I'll specify that first. So I need to apply integer to every data type that is present on inside this list. Let's run it. Run. Run. One space, two, three, space, four, space, five.

7:59 - enter and let's run the next one now okay it's a lazy executioner so let's

8:07 - apply list and now we have the object ready so we have the input from the user which is

8:15 - in proper number format and it is stored properly we can apply the list actually over

8:21 - here only so it will be simpler for the user I mean the person who is going to access it one

8:27 - space, two space, three space, four, space, five. And we can remove the list from here.

8:36 - And run this. Oops, run this. Okay, I forgot to hit and enter for the previous one. And run this one. So we have

8:45 - have one, two, three, four, five taken as the input. We can again apply the same, this thing, logic. So, list of map of lambda, X, colon,

8:57 - squared on input list. Instead of numbers, we'll do it on input list. So now we have squared the

9:04 - numbers in the input list now. I hope everyone understood the basics of map function and you

9:12 - understood how do we create map functions. Now let's take a couple of advanced examples. Okay?

9:19 - Or advanced example or some other examples to learn. So let's say we again have an iterator like words

9:26 - and it has words like what hello comma world comma python so for example we have these three

9:41 - things as stored in the list what we want to do is we want to make all of them as uppercase okay so we

9:48 - can do it using the map function once again we say map and we say str dot upper

9:56 - And on what? We have to apply this function on the words. So we do something like this. Words. And again, it's a lazy executioner. So I'll pass list before only. Like I'll ask it to convert it in the list. So if you see now, all the characters which were lowercase have now become uppercase. I think there should be something like capitalize. Capitalize. So what this will do is capitolize.

10:26 - It will capitalize the first word and the remaining words remain as it.

10:34 - This makes more sense. So string dot capitalize will capitalize the first word.

10:38 - What else can we do? Now let's take two lists. So let's say we have two lists.

10:45 - Like what exactly are we trying to do over here? We will try to add

10:56 - What do I mean by that? We'll see in the example. So over here we will do

11:02 - list 1 is equals to a list of numbers 1, 2, 3. And then list 2 has elements like

11:17 - let's say 4, 5 and 6. What we are going to do is we are going to use the map function. So let's start coding it out.

11:26 - of map by default I'll apply map every time list before map every time because it is a lazy

11:33 - executioner okay so what we are trying to do we are trying to add the elements of the list

11:39 - element wise I mean add the elements of the list element wise so that means I want to add one

11:45 - plus four two plus five and three plus six and store it in a new list so how do we do it?

11:50 - we take we apply the map function and we say that apply lambda

11:56 - on that we take x comma y as the input the two elements that will come and then we do x

12:04 - plus y this is our lambda logic now let's try to apply it on list one

12:10 - list two what does it return it returns the addition of one plus five in the first position

12:17 - one plus four in the first position two plus five in the second position and three plus six in the

12:22 - third position that's how we add the elements of a list element

12:26 - once okay now one more example like let's say if we want to add

12:36 - uh not add if you want to create a list based on a list so let's say i have a list of names which is

12:44 - something like amit and let's say rajan and let's say rajan and let's say rojit

12:56 - so we have names of varying length that we make a different name let's say aryan this time okay

13:05 - so i will make it i want to take a longer name that's why i change rajan to rachindra

13:13 - so amyadr and aryan we have three names and what we want to do it what we want to do is apply

13:20 - the function to calculate the length on the string and create a list so what

13:26 - exactly do i mean by that is we will be creating another list so we will say lengths

13:33 - is equals to list of map list of map of len so i want to apply length on every element of the names

13:46 - and store it inside that so let's see what is stored in lengths so we have four eight and five

13:56 - meaning four is the length of ameth eight is the length of rajindra and five is the length of

14:03 - aryan i hope everyone understood this example now let's see one more example where we'll try to

14:10 - apply a complex function so these were inbuilt functions that we were applying now let's try to

14:16 - apply a function that we define a user defined function so let's say we have some temperatures

14:26 - showed in Celsius form so Celsius is equals to temperatures 0 comma 20 comma 30

14:36 - comma 40 okay we want to convert these temperatures from Celsius to Fahrenheit so we can create

14:43 - a function for that DEF C to F Celsius to Fahrenheit it takes the input temperature

14:51 - and then it returns the converted temperature so return

14:56 - in brackets we will say temp into nine divided by five now don't ask me sir what are you

15:05 - typing this is the formula to convert celsius to fahrenite so we multiply nine by five and then we

15:12 - add 32 to the result this will give us the fahrenite values so you will say

15:16 - Fahrenheit F-A-A-R-F-A-H-R-E-N-H-E-I-T.

15:25 - F-A-E-I-T-F-E-E-I-T-F-E-E-T-F-E-E-E-T-F-E-S-E-E-E-S-E-E-E-E-S-E-E-E-S-E-E-L-S-E-E-E-S.

15:43 - And then let's print

15:46 - Fahrenheit in the next line run so now if you see zero degrees Celsius is nothing but 32

15:53 - degree Fahrenheit 20 degrees Celsius is 68 degree Fahrenheit 30 degrees Celsius is 86

15:59 - 30 degrees Celsius is 86 and 40 degrees Celsius 104 degrees Fahrenheit don't worry no one

16:04 - will ask you to remember the formula for conversion just to an example that we wanted to

16:08 - apply okay now one last example on map then we will

16:16 - stop over here let's say we have a list of numbers once again okay we have list of

16:22 - numbers like one comma two comma three comma four comma five and we want what what we want to do is

16:31 - we want to create another list which will store odd even values based on these values like if

16:39 - this value is odd it will store odd if this value is even it will store even so how do we do it

16:44 - using map function so let's create a list of map and we say lambda we are going

16:54 - to use lambda for that x colon we say even if x modulus 2 is equal equals to 0 so simple right like we are

17:11 - saying return e1 or

17:14 - save even when x modulus 2 is equal equals to 0 else like if this condition is not true

17:21 - then return odd okay apply this on what apply this on the numbers and let's see what it is

17:29 - creating so it is creating a list now we have odd for first position even for second

17:35 - position odd for third position even for fourth position and odd again for the fifth

17:40 - position so this is how we can apply complicated logic

17:44 - as lambda even on a simple map function so map function basically you need the expression

17:51 - or you need the function that needs to be applied and on right hand side you need the iterable

17:58 - i hope everyone got the concept of map functions now let's go back to the slide

18:14 - and try to implement yes now it's time for you guys to go ahead and try to implement

18:21 - the map functions like not implement the map function but actually solve some questions on map

18:27 - mcqs plus coding questions please go ahead and get started

18:44 - I don't know

19:14 - you know

19:44 - I'm

20:14 - I'm

20:44 - I'm

21:14 - I'm

21:44 - I'm

22:14 - Yes,

22:18 - Yes, once you are done, once you are done with the

22:29 - once you are done with the

22:33 - with the MCQs, please go ahead and try to solve the coding questions.

23:03 - You know,

23:33 - I'm

24:03 - I'm

24:33 - I'm

25:03 - I'm

25:33 - I'm

26:03 - I'm

26:33 - Okay

26:37 - Okay

26:41 - Okay

26:45 - I see

26:46 - I see a lot of you have

26:47 - a lot of you have

26:50 - Okay, I see a lot of you are still doing it still doing it. Let's

27:07 - Let's still doing it.

27:08 - Let's give it another minute.

27:09 - Let's give it another minute for everyone to complete to complete.

27:20 - You know,

27:50 - You know,

28:20 - Okay, I see that all of you are not done with the

28:34 - that's good to know, that's good to know, I hope you were able to solve the questions.

28:38 - I hope you were able to solve the questions and you learned something

28:41 - something valuable from this.

0:00 - And now guys, it's time to get started with the filter functions.

0:12 - So let me bring up my screen and let's get started.

0:16 - I hope my screen is visible and my video is visible.

0:22 - So this is the next function, next type of function that will be studying.

0:27 - We have seen what our lambda function, we have seen what our map functions, now we'll be looking at filter functions.

0:33 - So let's start with the same approach.

0:35 - We'll give the definition in the first cell.

0:39 - What is filter function?

0:44 - Okay, let's write the definition down.

0:48 - So the filter function is a filter function is

0:57 - used to extract elements from an iterable that meet a specified condition defined as defined by the function.

1:27 - working or the way in which filter functions work or the syntax in which filter function is defined is very similar to map function.

1:34 - Just the logic over here in map is we try to map a expression or map a condition to all the elements in the iterable.

1:42 - Over here in filter, we try to iterate, we try to filter all the elements in the iterable using a condition or by a condition.

1:52 - That's the definition. Let's look at the syntax. How do we define?

1:57 - A filter function. So syntax is pretty straightforward. We say filter. In round brackets, we give the function that we want to filter by and we give the iterable. So very similar to what we have seen in map right. Like it is, it has the function or the criteria on the left side and then the iterable on the right hand side. Now quick things to note or to remember about map functions.

2:25 - Map functions, similar to map functions, even filter functions are a lazy execution or lazy evaluation kind of a metric or a function.

2:37 - So it returns an iterable and not a list directly.

2:41 - So it doesn't execute whatever condition you apply. It waits for you to ask for that.

2:46 - So whenever you ask for the list or any interval, it will then perform the operation and give you the result.

2:52 - And usually what happens in filter function,

2:55 - functions is whatever function that we apply right it has to return a yes no kind of a result like a Boolean result whether the table fits into that criteria or not whether the filter fits if yes then one if no than zero okay the common use cases where we can use filtering filter functions is to find even or numbers is to find whether a string is empty or not if the length of the string is by of some length or not or extracting some content based on a criteria.

3:25 - area. Okay. So basically filtering operations we can do. Let's get started. Let's create a very simple filter function. So the task is to extract all the even numbers or even numbers from the list. Okay. So which list? We are going to work with this list. List one is equal to a list of let's say 20, 10.

3:55 - 11, 12, 12, 13,

4:00 - comma, 14, comma 15.

4:02 - We have elements like this.

4:03 - What we want to do is we want to use the filter function to extract all the even number

4:08 - element elements.

4:09 - So let's see how do we do it?

4:11 - Again, so we start by saying filter.

4:16 - And what condition?

4:17 - The condition can be given using the lambda logic or the lambda function.

4:20 - So lambda X colon

4:22 - X.

4:25 - percentage 2 is equal equals to 0. That means if X is divisible by 0, it will return the number. It will return X or else it will not return.

4:40 - Okay. So comma, let's say list 1 and run this. So as I said, it's a lazy evaluation metric or a function. So we need to apply list on it.

4:54 - list and run. Now, if you see, it is extracting the even numbers for us.

5:00 - 10, 12, and 14 are the even numbers in this particular list. How is it doing it? So we are given this

5:06 - condition, right? X percentage 2 is equal to equal to 0. Only then it will return X or it will not return.

5:15 - Okay. Now let's go ahead and try to take a couple of more examples on different data types. So let's say we have strings or we have

5:23 - string data like this. We have information hello in the first one, comma.

5:31 - Second word is empty. There is nothing there. Third word says world.

5:38 - Fourth word is again empty. Fifth word is again empty. Fifth word is again empty and the last word has

5:43 - Python in it. What we want to do is we want to do is we want to filter. We want to filter the strings.

5:53 - which are not empty.

5:58 - So we want to extract all the string elements which are not empty.

6:01 - That means they have some information in it.

6:05 - Okay.

6:05 - So how we can do it?

6:06 - We can say non underscore empty or we can directly apply it.

6:13 - Let's let's try that.

6:15 - List.

6:17 - Filter.

6:18 - And then we say lambda X colon.

6:23 - length of X is greater than 0. Okay. And then we give one more comma and we say on strings.

6:35 - Let's see. So it is extracting hello world and Python. It is not extracting these ones. Okay.

6:41 - The ones which are empty strings or which have a length of 0. Now what if someone gives a space by

6:48 - like by mistake or if it has a space in between some of for some reason?

6:53 - Then what will happen?

6:56 - This logic will not directly work because the length of this string which has a space is greater than zero, right?

7:03 - That means it will be captured.

7:05 - So how do we tackle this?

7:06 - Instead of saying length in that case, we can do X dot strip.

7:12 - So strip is a function that we apply on string.

7:15 - It removes blank spaces and in that case, it should work.

7:18 - So run this.

7:19 - So now if you see, it is not extracting the space element as well.

7:23 - Because it will remove the space element. So it will strip out the extra spaces and then return the result.

7:30 - So whatever is being left after removing spaces is returned. So nothing is left. So that's

7:35 - when nothing is returned after applying strip on the space. I hope everyone understood this example.

7:43 - Now let's take another example where we try to extract the numbers from a list of numbers. So it says extract.

7:53 - numbers between 10 and 20 from the list.

8:02 - So we have numbers is equals to let's say we have something like 5 comma 10, 15,

8:11 - 20, 25, comma 30. What we need to do is we need to use the filter function and extract

8:19 - all the numbers which are between 10 and 20. So list of filter, we say lambda

8:28 - x colon. X, I think the condition could be written as 15 or 10 less than X less than 20.

8:43 - Now we want to include the last numbers also. So I'll keep, I mean 10 and 20 also. So I'll keep

8:49 - equals instead of just less than I'll say equals also and comma. I'll say numbers. Let's run this. So it is returning 10, 15 and 20 because they are between 10 and 20. So I'll say inclusive. Okay. Inclusive meaning include 10 and 20 in the result. Awesome. I hope you guys are clear with this. And there are no questions in filters of

9:19 - So let's take a little bit more complex example to understand the concept of filters now.

9:25 - So over here what we will do is, so over here what we will do is. Okay. So over here, what we will do is we will say filter out students with score above 17. So you will be given. So you will be given. So you will be given.

9:49 - a dictionary of student whose scores are between 50 to 100 and we need to filter the student name. So we need to filter the students whose scores are greater than 70. Like basically these students have passed. Okay. So what do we do? What do we do? Let's create the dictionary. Students is equal to a dictionary. Sorry, a list of dictionary. A list of dictionary. And we do something like.

10:19 - let it and enter like this. Let's say the name of the student is the first key that we have. And it's a myth always starts with it. So and then we have the score of the person. So score is let's say what. Amit is a good student, right? So he'll get 90.

10:49 - The second element or the second dictionary is for the second student. So name of the student is let's say this time Ashish. Kama. Score of Ashish is let's say, let's say, 85. Then forgot to it and enter. Then we have the name of the student.

11:16 - Let's say this guy is

11:19 - So for some reason he was not able to clear or he didn't get above 70. So he got 68. And let's say we have one more shooting. Name Charlie. And this guy scored.

11:49 - 55. So we need to filter this list of students who have score greater than 70. That's the passing mark. How do we do it? So we'll say pass underscore students is equals to a list of filter. And then we do, we apply the lambda function. So lambda student. So the input argument is student. So we get every dictionary as the input.

12:19 - And then we say student square bracket score greater than 70.

12:29 - So we are extracting the score from the student dictionary and then we are checking if it is greater than 70.

12:35 - And we apply it on what? We apply it on students.

12:38 - And then let's print past students and run this.

12:49 - It gave an error, passed the students. I made a typing mistake and done it. So now we can get the list of students who have score greater than 70, which is Shivam and Ashish. Arrian and Charlie had a score less than 70. So they did not pass.

13:07 - I hope everyone is now understanding the concept of filter functions. So to reiterate, filter function is again like a similar function as of map functions, but it has limited functionality.

13:19 - It only work with yes-no conditions in the expression part.

13:24 - Like you can only pass yes-no, yes-no.

13:26 - So that will filter based on that.

13:28 - It's a lazy executioner.

13:30 - So only if you ask it to convert it to al-hish, it will convert it, else it will not do it.

13:36 - Okay.

13:37 - And then common use cases we have seen like filtering numbers of list, filtering,

13:44 - list of strings, filtering list of dictionaries.

13:47 - These are the common application that we can upload.

13:49 - type of filters. So let's go back to the slides.

14:00 - Okay. So now it's time for you guys to apply the concept of filters on the MCQs and the coding questions that you will be getting. Please go ahead and get started.

14:19 - Thank you.

14:49 - Thank you.

15:19 - Thank you.

15:49 - Thank you.

16:19 - Thank you.

16:49 - Thank you.

17:19 - Thank you.

17:49 - Thank you.

18:19 - Yes.

18:26 - Yes, once you are done to solve the coding.

18:49 - Thank you.

19:19 - Thank you.

19:49 - Thank you.

20:19 - Thank you.

20:49 - Thank you.

21:19 - Thank you.

21:49 - Thank you.

22:19 - Okay.

22:49 - I see that a lot of you have

22:51 - to solve the questions and coding, coding, coding, coding questions and

22:55 - questions and some questions.

22:56 - Let's give it another minute for everyone to complete questions.

22:58 - Let's give it another minute for everyone to complete because some of people have not completed.

23:19 - Thank you.

23:49 - Okay, I see that almost everyone is now done with the questions, coding questions and MCP questions.

24:07 - I hope you guys are clear with the concept of filters now.