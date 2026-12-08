0:00 - Hello, welcome students to our other topic, sets and tuples.

0:17 - Today we will be learning sets and tuples.

0:21 - We have seen lists already.

0:23 - So now we will see why do we need sets and how that sets and tuples benefit us,

0:29 - why do we need it? How to implement it? So we will try to answer all these questions.

0:51 - Let's see it. Before directly jumping onto what are sets and tuple? Let's try to answer one question.

0:56 - What are mutability and immutability?

0:59 - But I have immutability and immutability.

1:17 - And immutability.

1:18 - We have already seen the strings are mutable or immutable.

1:29 - Strings are mutable or immutable?

1:35 - Strings are immutable.

1:38 - We cannot modify it.

1:43 - Similarly, list are mutable or immutable?

1:48 - Think, list are mutable.

1:54 - Means we can modify it.

1:57 - right so if i write a definition of mutability it says you can directly modify the creation of

2:19 - of basically creation of the object we can call

2:25 - okay basically if i say

2:27 - after creation of list you can add and modify and modify it. Okay, and immutable, basically, if I write a definition of immitable, an object, an object.

2:57 - an object whose internal state state cannot be

3:12 - not be changed.

3:18 - This is a probable definition of the immutability and immutability.

3:23 - Now let's see.

3:24 - Now let's see.

3:25 - Now let me give you two.

3:26 - give you two images and tell me which item according to you should be mutable or immutable.

3:43 - Okay, now let's see this images.

3:56 - See this images and tell me which thing should be mutable and mutable according to you.

4:08 - Think, take your time.

4:26 - So let's answer it. What is this?

4:33 - If I say, let's a second, yes, let's see here.

4:41 - If I say this is the details printed on on our records on our records.

4:56 - displayed for ATM. So what it should be? It should be mutable or immutable?

5:10 - Tell me. Yes, it will be a immutable thing. Because if you are displaying any records and a name, your card number, on say, you're

5:26 - bank transaction app, maybe or Yono app, maybe some money banking app.

5:33 - So you will not be, you don't want that someone should modify it, right?

5:37 - So it will be immutable.

5:39 - Okay.

5:40 - Now discounts, you're offering a discount or some items.

5:45 - Should it be mutable or immutable?

5:48 - Think in that perspective that it is displayed onto your screen.

5:53 - Do you want someone to change it?

5:55 - No, right? So that is also an immutable.

6:00 - Because if you allow anyone to change it, so anyone can apply any amount of discount on it, right?

6:10 - So now let's see this date modification. That is fine. It can be mutable.

6:18 - See, every time when you're trying to identify which item is mutable or immutable?

6:25 - it is not fixed that it should be mutable or immutable only.

6:29 - You need to think the perspective of it.

6:32 - In that perspective, will that be mutable?

6:35 - Will that be immutable?

6:37 - In that perspective, what is, what it should be that you need to think, right?

6:44 - This is the user details that maybe say your Facebook profile, you are maintaining your records, that you can change.

6:54 - You can change it at the backend. You can change your name. Any username you can pick up.

7:00 - That can be also a mutable thing. Right? So now let's see. Then now we have an idea of what are

7:11 - mutability and immutability? Mutability. Now see what are sets? We have already studied list. So why?

7:24 - do we need sets? If we already have list, so why do we need sets? And then what are sets?

7:54 - So how to declare a list? Using square brackets, right?

8:00 - A, B, A, A, C.

8:09 - Right?

8:09 - If I declare some list like this, if I declare some list like this, if I declare some list like this,

8:24 - A, C. All members can be there, right? But it is set, it does not like this. It will not be like this. Because by sets do not

8:39 - not allow duplicates. So here are going to be the first definition.

8:51 - Okay.

8:52 - Similarly to list sets are used to store multiple values in a single variable.

9:21 - Then sets are declared using using curly bracket. So how you say one

9:51 - we see this way you will declare a set okay but what is the one thing that is very

10:04 - disappointing about set not disappointing see first let's see sets are unordered

10:16 - basically we do not have any defined for set.

10:21 - So what can be a disadvantage of it?

10:24 - If we are saying there is no defined order in the set, means there is no indexing.

10:32 - If there is no defined orders, can I perform indexing on it?

10:36 - If the order 0, 1, 2, 3 is not fixed.

10:40 - So can I apply indexing on it? No.

10:43 - Sets are unordered. It can be in any order.

10:47 - It can be in any order.

10:48 - So no indexing and slicing.

10:51 - we can do basically I'm saying no fetching possible no fetching possible no fetching possible

11:06 - okay and this point we are already seen so basically if I simply infer it

11:16 - they only continue

11:21 - unique values. So the only positive that I can see now, if I have, if I want to

11:31 - eliminate that there should not be duplicate values. So what is the best way of doing it?

11:35 - create a set, right? It will help us to avoid a duplicate values, right? Now let's come

11:44 - to our code. Let's see the syntax and let's try to make a

11:51 - some code okay as equals to say I'm creating one three five one two

12:16 - two see one thing you can see one thing you can

12:21 - can observe. I have entered one two times. One, one. It only took one, one time,

12:29 - single time only. And two, three, five. It automatically sorted the order also. Right? But it does

12:38 - not guarantee that it should be sorted. Let me check it. So if I write eight, nine, seven, a two, two, three, seven, six, five,

12:51 - three, three, something like this. See, one, two, three, four, five, six, seven, eight, nine.

12:59 - Out of this all unordered, duplicate, all values, it gave me sorted output. But now, if I now, if I

13:08 - now try to include some different, different value, 11, 67, 10, four, 13, 13, 13, 13, 13,

13:21 - 45, 32, 33. So see, it is giving me a sequence, but where 67 is coming me and 11 is coming early.

13:40 - So we cannot say it is giving me a sorted output, but we can say, yes, it can give. So that's why we are seeing set is our unordered.

13:48 - There is no defined order.

13:51 - on it right and one thing we are sure all the values are unique that is a plus for us right now

14:00 - let's see how if i want to search any element in a set how i can do it if i want to set is my

14:07 - 67 is present in set or not so what i will write print six seven is

14:21 - true. 68 present. False, right? So basically what we are doing here, we are

14:31 - are searching an element and set. Fine. Let's see more what more we can do is set.

14:51 - If you have already a list, okay, one, two, one, one, one, one, one, one, one, three, three, three, just like this, you. Now, what you need to do? You want to convert this list into a set.

15:21 - With the help of this function, you can simply do it.

15:28 - See how easy it is if you have some data and you want to only have a unique values.

15:36 - You just simply pass it as a set.

15:40 - It automatically sorted the data, not necessarily, and give us the output.

15:47 - Now, you can convert this back to a

15:51 - list. The same output, okay, we will see, don't worry, in the upcoming part.

15:58 - If you have a list, the best way is to convert the set, convert the list into a set, all the duplicates

16:06 - will be removed, then convert back to a list, further use it, the indexing part. So by

16:14 - interrelating, by interconversion, you can use sets and list and take out. And then take out.

16:21 - the advantages of sets okay now if i want to add an element into set so we have

16:29 - one method set a dot sorry let's s dot add so so in this i want to add some element

16:44 - okay so let's add so let's add 99

16:51 - and printers so 99 has been added here so now you can observe earlier the

17:05 - 45 was coming at the last still 45 is coming at the last and 99 came at

17:11 - the second last position but I added the 99 just now only that defines that

17:17 - sets are unordered there is no defined order of it.

17:21 - Maybe in different machine, it can give different output.

17:26 - Okay?

17:26 - Now can even tell me what is the advantage of not defining any order?

17:34 - Sorry, you know, like the bikar's a kind of, like there is no order.

17:39 - There should be some order.

17:42 - Now tell me, if you are making a queue and you are not managing the queue,

17:48 - do you need to appoint someone?

17:51 - If you're not managing any Q, so you need not to appoint any someone person, right?

17:57 - So you are saving your resources.

17:59 - So in terms, if you're not focusing on the order, you're making things faster.

18:06 - Means you're not keeping any check on it.

18:08 - You are just, okay, take a position, take a position.

18:12 - So this actually makes things faster.

18:16 - But if you need to do a checking, indexing, everything, everything you know,

18:21 - to perform. So that also consumes some time. So that's why being an on-order makes the

18:28 - sets fast also. Right? And how let's see another method of creating a set. How you can

18:37 - create a set. Say let's see, you are creating a set with the help of function.

18:44 - Okay. This function, you can say Apple.

18:51 - cherry banana. Okay. Okay. Did we miss anything? Ah, this is not close. Yes. So we created the set with the help of set method. Here we created the set with the set with the

19:20 - Curly braces.

19:32 - Okay. Now if I want to print banana, see, Apple I added at the first place, it came at the last place.

19:40 - Cherry, banana, no order. Okay. Okay. Now let's see. If I want to print the elements the set using a foreloop.

19:50 - I can do it. For I in T.

19:57 - Means, now see how this fall loop works in this way? For I in T, pick one element from T and print that

20:06 - element. Then pick another element from T, print another element from T, print another element from

20:14 - T, print it. Pick another element from T, print it. Pick another element from T, print it.

20:17 - banana cherry apple. It printed it. So this way you can simply write it for I in T.

20:26 - So it automatically run to all the elements. I'll pick by pick one by one.

20:33 - So adding part is clear. Now let's see how to remove an element in the set.

20:47 - the element

20:49 - form set

20:57 - okay we can simply use d dot remove apple

21:09 - okay

21:10 - it has removed

21:17 - Okay, good. We can use another thing called T dot discard. Discard Banana.

21:47 - meaning of difference between remove and discard so now let's try to do one thing let's

21:54 - try to again remove now my string does not contain apple right it does not contain apple right now i

22:03 - again try to remove apple so what it is saying key error it is saying there is no apple

22:12 - because it has already been removed

22:17 - right but now let's try to discard it banana it not give any error so means if you're

22:26 - trying to delete any element that is not present in the set so remove will give an error that there

22:35 - is no such key right what are you trying to delete but alternate discard is simply try to remove it

22:43 - if there is no element it will not give you an error so remove

22:47 - we'll throw an error by telling you that there is no element to just acknowledge you and discard

22:54 - simply say hi calm o goa calm done right so i think this difference should must be clear to you

23:06 - now let's come back and now let's see what are tuples

23:17 - Tuples, you can say it's a sibling of the list.

23:35 - by a list couple is a sibling of list so if i'm saying sibling of list so if i'm

23:45 - say sibling of list so means definitely my indexing and slicing should be there right indexing

23:55 - and slicing in our list a slicing indexing and slicing were there right so indexing and slicing must be

24:03 - there but what is the main thing that the upper is immutable

24:08 - immutable data object it is immutable data object it is immutable data object

24:20 - object okay basically you cannot manipulate it

24:33 - if i am displaying the exam results of any assignments i do not want anyone to modify it

24:43 - so i what i will do i will create it as a tuple to safeguard my progress right i do not want

24:51 - someone to manipulate it so now let's see how we can create a double

25:03 - this time i want to use round brackets one two seven four nine that's it say ten

25:16 - so this way i can create a tuple by using round brackets round brackets round brackets are for

25:27 - tappell curly brackets are for sets square brackets are for lists square brackets are for list

25:33 - okay now let's come back to our coding part let's try to see okay okay

26:03 - t equals to one two six seven now let's try to print the type of the type of t class double right it is not try to print any duplicate value

26:29 - right so mean so means there is a tupper type and let's try to print t it did not remove any duplicate value right so means there is a

26:32 - indexing or definitely be there and duplication value will be there right up if you are

26:38 - not able to say modi add it if i if i do not me i want not able to modify this value six so

26:48 - and but i still want i have one more tupper t one seven six five

27:02 - i have one more tuple so what i can do i can simply create one more tupper t3 and i can

27:11 - simply add t plus t1 and print t3 so this way i can merge two tuples

27:24 - see order is maintained means there is defined order in the tuples

27:30 - and now let's try to perform a slicing on it print t slicing kofunda that is same

27:41 - colon colon means i want to print all the elements okay now let's print for t3

27:51 - all the elements now i want to reverse it minus one minus one

28:00 - four five seven eight eight eight till one i reversed it also and just try to print only even elements colon colon and

28:30 - I want to only print

28:36 - oh sorry two screw I only printed the even printed the even elements one

29:00 - okay then i took the step two

29:12 - one then see six six okay just a second

29:30 - this is my trace fine one six then eight then seven then four and then one

29:42 - so it printed out the all the even elements even elements in the set

29:56 - this is the same thing this is the same thing so this is the same thing so

30:00 - the need is clear why do we need apples any result any website anything that you

30:06 - want do not want anyone to modify it or maybe you do not want accidentally modify it

30:10 - see even if you are working in an organization if you're a manager and if you are sending

30:16 - some file to your team members and you do not want that they accidentally modify it you just

30:21 - want it to them to just check the data and revert it back to you so you do not want

30:26 - them to modify it so what you will do not want them to modify it so what you will do create as a

30:30 - couple ask them just quickly review it whether my code is fine or not then take it back

30:36 - then you will create it as a tuple and finally if you want to actually change the data then

30:42 - you can what are you can do you can simply convert into list we will see now how we can do

30:47 - it if i have a list i know how to convert into set with these uh using this set word

31:00 - But if I have a tuple, see I have a list 1, 2, 4, 6, 6, this like this 9, 5.

31:30 - see the list we have converted in tappell the same way that we converted list into set

31:48 - now let's do reverse way round now

32:00 - List double one.

32:30 - Now let's see.

32:37 - Just a second.

33:00 - I'm creating a variable name.

33:08 - What is this issue?

33:13 - Tupper one is our tupper.

33:15 - Tupper.

33:17 - Let me see.

33:22 - Okay.

33:23 - Okay.

33:28 - Okay, let's see.

33:39 - Oh ho, I have created the list name here like I need to do Yon list one.

33:49 - See what was happening?

33:51 - I was trying to convert into list.

33:55 - So I already created one variable called list right here.

33:57 - right here and I tried to modify it. It's already a variable here. So now what we need to do?

34:04 - Restart session and run all. I want to remove this variable. Then it will be fixed.

34:26 - See, now it's working fine. So my Tupper has been converted into list. Print. List. So see how it's easy to convert

34:55 - Tupper into list, list into set. So we can use all the advantages of sets.

35:01 - You can save your data with the tuple and if you want to modify it, convert into a list.

35:07 - So this way you can convert list

35:10 - list into tuple, list into set, set into tuple, set into tuple, set into list.

35:15 - Okay, fine.

35:17 - So now you will be displayed some five questions.

35:21 - Now try to solve that questions based on the topics that we have started.

35:25 - Thank you.

35:55 - Thank you.

36:25 - Thank you.

36:27 - Thank you.

36:29 - Where are we going to be?

36:31 - Where are we going to be?

36:32 - Thank you.

37:02 - Thank you.

37:32 - Thank you.

38:02 - Okay.

38:32 - all the question. Now let's move forward.

0:00 - now let's see what is this topic topic key value pair or we call it as a dictionary also what is this

0:17 - so let's try to see key value pair or you can say dictionary what is this

0:30 - Python dictionary is ordered ordered collection of items

0:57 - okay now let's see what is the need of it now tell me if i am declaring

1:05 - something zero one these are my indexes at zero the thing is

1:13 - say football at my one value the thing is see bat at

1:27 - when there is a normal ball that is cricket ball there can be a let's say badminton

1:43 - shuttle and like this one will you be will you be able to remember at the

1:57 - 012 on which indexes that value is there will this indexes are these indexes is giving any

2:14 - information to us is it helping us to remind me or keep in a note that these elements are

2:22 - what elements no right so now let's see

2:27 - If I would simply replace zero by, say, ball equals to football, cricket accessory, bat again cricket accessory, one, cricket accessory, one.

2:57 - ball badminton

2:59 - okay

3:11 - badminton

3:13 - so like this.

3:14 - So if you just see, instead of using the indexes,

3:18 - I use some relevant strings, right?

3:24 - And now you can say these strings are making much more

3:27 - sense than this indexes, right? So this is the advantage and welcome to the topic of key value pairs. What is key? This is key. Index will be this key. And what is value this? And when we do a naming convention in such a way, we can use our own key.

3:48 - Means key will be treated as index. Tree will be, key will be treated as index.

3:57 - index. So thus combination will be known as key value pair and we will call such all

4:03 - combination will be as dictionary. Why we are calling in the dictionary? In dictionary, if

4:12 - you can see in dictionary what is there? There is a name of alphabets, right? Defined indexes are there.

4:21 - Similarly, we have key here as an index. Right?

4:26 - Right? Now let's just see what are some rules.

4:32 - A dictionary is changeable.

4:38 - Is changeable.

4:43 - And does not allow duplicates.

4:50 - So dictionary does not allow our duplicate values. Does not allow

5:16 - duplicates.

5:18 - Okay.

5:19 - Now we'll see how we can declare it.

5:25 - So keys must be unique.

5:31 - And values can repeat.

5:39 - Means what I can say,

5:44 - if I'm creating dictionary A,

5:47 - can be 5, but B also can be 5. But this thing should not be repeated. So keys must be unique and values can repeat. This can repeat. I think the difference should be clear to you. Okay? So now let's do one thing. Let's directly come to our editor and now.

6:17 - and now let's see some code.

6:35 - How to create a dictionary?

6:37 - Simple fund up.

6:39 - Date, say I want to create a dictionary date.

6:42 - Then curly brackets open.

6:46 - open enter again now let's create a value a ball

6:54 - equals to say I want to say football

7:02 - then comma press enter

7:16 - back. Now what you need to observe here, this colon is separating our key.

7:32 - This is on the left side it's a key and on the right side it's a value.

7:40 - And it is separated by comma. So this one key value pair.

7:45 - Another key value pair.

7:47 - Okay. Now let's try to run this.

7:51 - And if I have print,

7:53 - print type of dict.

7:59 - Okay?

8:13 - Now this.

8:14 - Now this part of dict is called class dict.

8:15 - is clear. Now how to print this thing? If I want to print, okay, now this is one dictionary.

8:23 - Print simply by if I say dict, it will simply print it.

8:29 - Print dict.

8:33 - Now if I want to print the value inside ball.

8:44 - because ball is our index, right? So if I want to check what is our index, what is the value at my index ball?

8:55 - At index ball, the value is football.

8:58 - What is the value at my index cricket?

9:03 - The value is bat, right?

9:06 - So this way you can print the elements.

9:09 - Now you can see the advantage of it.

9:11 - By creating a dictionary, you now

9:14 - create your own customized indexes, right? And now if you try to just do one thing here,

9:21 - again, create a ball. And this time you added basketball. You create a basketball.

9:44 - Now let's see what will happen. Now if you want to print ball. So now what it will print?

9:50 - It will print basketball means you if you're creating a key again with a different value, so the new value will override the older value.

10:08 - There can be only one value, right, to the specific key. But yes, cricket can also

10:14 - take basketball. The values can repeat but key cannot repeat. So this has overwritten it.

10:19 - Fine. So now let's try to do let's try to make some key value pairs.

10:25 - Okay. Now let's make some good data that we will also appreciate that we are minting in data.

10:36 - So data of employee, need of employee.

10:43 - So we are making a key call name.

10:50 - And inside this key name, I'm maintaining our list.

10:57 - Say, Ram, Sham, Ghansham.

11:09 - roll number.

11:22 - One, two, three.

11:26 - One, two, three.

11:30 - Let's keep it, these two,

11:39 - Now if I want to print data of employee all the employer names.

11:53 - Ram, Shiam and Gansham.

11:57 - And if I want to print the data of employee number one, I want to only print RAM, then I will use index zero.

12:06 - So I have created a key.

12:08 - a key of my own choice, that is name.

12:12 - I insert this, that key I passed complete list,

12:16 - making it more flexible because now that list will be having an index is 012,

12:23 - 012.

12:25 - So 1, it will print sham and 2, it will print Ghan Shah.

12:31 - Similar to indexing.

12:34 - So now you can see the benefit of it.

12:36 - What is the benefit of it?

12:38 - You can simply iterate over lists with your own variables, everything you can do,

12:44 - manage multiple data at one place, complete organization data,

12:48 - name, role number, effective, giving a good indexes.

12:52 - So now see how dictionary is helping us a lot, right?

12:57 - So now let's see what more we can do.

13:01 - If I want to print the length of

13:08 - date of employer. What will be the date of length of this?

13:13 - The length will be two.

13:16 - Two keys are there.

13:19 - But if I say length of D of name,

13:23 - now what it will print?

13:25 - It will print 3.

13:27 - Because now we are checking the length of this key.

13:31 - Length of this key name.

13:34 - And earlier we were checking the length of

13:37 - of dictionary how many keys are there getting the difference number of key value paired in dictionary

14:06 - Okay.

14:13 - Remember?

14:34 - Fine.

14:35 - Now, if I know this length funder, then I can run the loop for I in range

14:38 - the length of

14:39 - then I can run the loop for

14:44 - I in range to the length of

15:03 - and this is the closing of this.

15:13 - This is the closing of this.

15:16 - Okay.

15:18 - Length or deter employee, print.

15:23 - Okay.

15:24 - Simply let's name.

15:33 - print data of employee

15:50 - your name and I

15:55 - So what we are doing

15:58 - basically we are doing basically we can directly print

16:03 - Okay, Ram, name, none.

16:13 - What did we do wrong?

16:20 - Ram

16:23 - I value

16:32 - Lent is three, zero, one, two, three, how it is coming none.

17:00 - Why it is coming none here?

17:01 - Let's do one thing, restart and run on.

17:08 - Oh ho. I printed twice now.

17:17 - That is a need of printing here.

17:22 - Okay.

17:26 - Name Ram, name Shiam and name Shiam.

17:30 - Fine. It is printing fine.

17:34 - So this way you can use to iterate over the loops

17:38 - because you know till which point you need to run the loops.

17:42 - Fine.

17:43 - Now let's see.

17:45 - Let's try to create one more dictionary.

17:48 - So you are maintaining our data of a car.

17:53 - Okay.

17:56 - Now car name brand is

17:59 - Ford.

18:00 - Model.

18:01 - Mustang.

18:02 - Mustang.

18:04 - Ford.

18:05 - model.

18:06 - model

18:13 - Mustang

18:15 - Mustang

18:18 - Yeah

18:19 - year

18:22 - Let's say,

18:26 - 1965.

18:30 - Then colors.

18:32 - Then colors.

18:35 - We have red, white, white,

18:49 - white.

18:51 - Blue.

18:53 - blow.

19:00 - See, okay?

19:01 - So see, I have created a dictionary of car.

19:17 - We have one car called Ford.

19:19 - Model name Mustang.

19:20 - The year of this is 1, 19605, and now we have three color variants.

19:25 - So now you can see I have made a dictionary in such a way that in the colors we have a list and

19:30 - rest all I have a list.

19:31 - a single single value right so this way you can create a customized database of your

19:39 - own keeping all the information so if you want the customer comes which which colors do you

19:46 - have you can simply print car and simply print colors what colors you have so see how

19:59 - how easy it has become to manage the data in dictionary.

20:04 - In list, you can only have one element.

20:06 - Now even a list also can be stored as a dictionary and the one key you have associated with it.

20:12 - Right?

20:13 - So the dictionary helped us a lot to maintain the data well.

20:18 - Right?

20:19 - Looping part you have got it.

20:22 - Now if you want to change the color of it, if you want to change the color of it, if you want to change car,

20:29 - colors.

20:30 - Instead of red, so the red color is not available now.

20:38 - What you want to do?

20:39 - Instead of red, read it has your location and you wanted to that only yellow is available now.

20:47 - Simply write it and run it again.

20:59 - See, now see.

21:05 - How simple it is to update the data on the dictionary, right?

21:12 - Now let's see how to remove the element from dictionary.

21:15 - If I simply write, car dot pop colors, car, car, pop, colors, car, car, pop, and I'm

21:25 - car dot pop I'm popping something and colors all this value popped out means

21:39 - basically what I did I if we have a dictionary remove the last key and give all

21:46 - the content status present inside it so and now if I now print car

21:55 - Now it will not have that color section because we have removed it and pop what

22:03 - it does, it removed the last element from the dictionary and give the output to us.

22:09 - Right?

22:11 - Similarly, if I want to particularly pop particularly pop, say here we pop by the key name.

22:24 - But I don't know what?

22:25 - know I do not know what is the last key name. What I will do? I will simply do.

22:30 - Car, drop, pop item.

22:41 - Year and 1965.

22:46 - I do not know what is the last key value pair, right?

22:50 - Pop item will give us the automatically last key value pair it will give us the automatically last key value pair.

22:54 - key where it will give us take it and remove it. Now let's check to try to print car now.

23:04 - Right. Now if you want to clear your dictionary, you want to empty it, car dot, simply clear it. Now let's try to print car.

23:24 - not sprinting as the empty dictionary.

23:33 - Fine.

23:34 - So I hope all these fundamental things that we have discussed.

23:39 - It must be clear to you.

23:42 - Must be clear to you, right?

23:45 - So now let's see some functions that we can apply on the dictionary.

23:54 - functions in dictionary

24:10 - okay now let's see what are what are different functions that we have

24:20 - get function.

24:24 - We already know how to fetch the data from dictionary.

24:29 - So since we have cleared our dictionary, let's do one thing.

24:34 - Let's comment all these things.

24:39 - I should have some data on.

24:47 - Restart and run all.

24:52 - So it will give the card.

24:53 - it will give the car dictionary back to me.

25:00 - Now I want to check print car dot get.

25:07 - Car.

25:09 - Okay, that's fine.

25:11 - Car dot get colors.

25:15 - Yellow, white and blue.

25:22 - using get we can directly access it with the help of index but we can still use the method

25:28 - called get right if you only want to see all the keys that are present into it

25:36 - car trot keys what all are the keys that is present

25:44 - inside my dictionary brand model ear colors all keys are at one plus if you only want to see

25:52 - the values, car dot values.

26:02 - Ford, Mustang, 965, yellow, white, blue, all the values at the one place.

26:08 - If you want to print car dot items, these are some math functions that we have, right?

26:15 - Car or items will give you a basically key value pair, brand model.

26:21 - model this is key value pair, this is key value pair, and this is key value pair, right?

26:27 - So I hope we have covered every aspect of the key value pair dictionary.

26:34 - So now we have some questions for you. Try to solve it. It will be displayed on your screen.

26:50 - So, you know,

26:52 - and the fact,

26:53 - I think,

26:54 - the fact of the people,

26:56 - you know,

26:57 - Excuse me.

26:59 - It's a good.

27:00 - And so

27:01 - you know,

27:02 - and

27:04 - you know,

27:05 - you know,

27:06 - and

27:07 - you know,

27:08 - and

27:09 - you know,

27:10 - and

27:11 - I think

27:12 - I'm

27:13 - so

27:14 - and

27:15 - I'm

27:16 - Thank you.

27:46 - Thank you.

28:16 - Thank you.

28:46 - Thank you.

28:48 - Thank you.

29:18 - Thank you.

29:48 - Okay.

29:52 - Okay, I hope you must be able to solve this question. Now let's move forward.

30:18 - Thank you.