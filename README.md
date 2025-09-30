# My bookstore 
## This is an online bookstore where you can get any kind of book that you like!

_**in this bookstore a client can authorize, look for books, look for authors, read information about book/author/publishment department, buy books, sign up, sign in, work in their profile (in meaning changing information about them and look through history of orders), filter books by popularity or price, add/delete/change data about books, add books to a cart for buying them. also there will be a page for each book with details about it. page for info about bookstore, contacts, delivery info, return + refund.**_ 🌷🌷🌷🎀🎀🎀

## Here's my endpoints for this application:


**_Books_**

**Request**: GET /api/books – a list of all books with filters (genre, author, publisher, price, sorting).

**Response body:** 
```json

[

  {

   "id": 1,
	
	"name": "Some Book",
    
	"price": 350
   
   },
  
  {
  
 "id": 2,
  
	"name": "Harry Potter",  
	
	"price": 200
  
  }

]
```

**Request**: GET /api/books/{id} – get detailed info about a book.

**Response body**:
```json

{

  "id": 1,
  
  "name": "Some Book",
  
  "price": 350,
  
  "genre": "Fantasy",
  
  "author": "John Smith",
  
  "publisher": "Penguin"

}
```

**Request**: POST /api/books – add a book (admin only).

**Request body**:
```json
{

  "name": "Harry Potter",
  
  "price": 200,
  
  "genre": "Fantasy",
  
  "authorId": 1,
  
  "publisherId": 2

}
```

**Response body**:
```json
{

  "id": 2,
  
  "name": "Harry Potter",
  
  "price": 200

}
```

**Request**: PUT /api/books/{id} – update info about a book.

**Request body**:
```json

{

  "id": 1,
  
  "name": "Hunger Games",
  
  "price": 280

}
```
**Response body**:
```json
{

  "id": 1,
  
  "name": "Hunger Games",
  
  "price": 280

}
```
**Request**: DELETE /api/books/{id} – delete a book.

**Response body**:
```json
{

  "id": 1,
  
  "name": "Hunger Games",
  
  "price": 280

}
```

 **_Authors_**


**Request**: GET /api/authors – list of authors.

**Response body**:
```json
[

  { "id": 1, "name": "J.K. Rowling" },

  { "id": 2, "name": "Suzanne Collins" }

]
```

**Request**: GET /api/authors/{id} – get author details + their books.

**Response body**:
```json
{

  "id": 1,

  "name": "J.K. Rowling",

  "books": [

    { "id": 2, "name": "Harry Potter" }

  ]

}
```

**Request**: POST /api/authors – add new author.

**Request body**:
```json
{ "name": "George Orwell" }
```
**Response body**:
```json
{ "id": 3, "name": "George Orwell" }
```
**Request**: PUT /api/authors/{id} – update author.

**Request body**:
```json
{ "id": 1, "name": "Joanne Rowling" }
```
**Response body**:
```json
{ "id": 1, "name": "Joanne Rowling" }
```
**Request**: DELETE /api/authors/{id} – delete author.

**Response body**:
```json
{ "id": 2, "name": "Suzanne Collins" }
```


 _**Publishers**_

**Request**: GET /api/publishers – list of publishers.

**Response body**:
```json
[

  { "id": 1, "name": "Penguin" },

  { "id": 2, "name": "Scholastic" }

]
```
**Request**: GET /api/publishers/{id} – get publisher details + their books.

**Response body:**
```json
{

  "id": 1,

  "name": "Penguin",

  "books": [

    { "id": 3, "name": "1984" }

  ]

}
```
**Request**: POST /api/publishers – add publisher.

**Request body**:
```json
{ "name": "HarperCollins" }
```
**Response body**:
```json
{ "id": 3, "name": "HarperCollins" }
```
**Request**: PUT /api/publishers/{id} – update publisher.

**Request body**:
```json
{ "id": 1, "name": "Penguin Books" }
```
**Response body**:
```json
{ "id": 1, "name": "Penguin Books" }
```
**Request**: DELETE /api/publishers/{id} – delete publisher.

**Response body**:
```json
{ "id": 2, "name": "Scholastic" }
```


 **_User_**

**Request**: POST /api/auth/register – register a new user.

**Request body:** 
```json
{

  "name": "admin",

  "email": "adminadmin@gmail.com",

  "password": "12345678"

}
```
**Response body**:
```json
{


  "email": "adminadmin@gmail.com",

  "password": "12345678"

}
```
**Request**: POST /api/auth/login – login.

**Request body**:
```json
{

  "email": "adminadmin@gmail.com",

  "password": "12345678"

}
```
**Request**: GET /api/users/me – get user profile.

**Response body**:
```json
{

  "id": 1,

  "email": "adminadmin@gmail.com",

  "password": "12345678"

}
```
**Request**: PUT /api/users/me – update profile.

**Request body**:
```json
{ "name": "admin" }
```
**Response body**:
```json
{

  "id": 1,

  "email": "adminadmin@gmail.com",

  "password": "12345678"

}
```

**_Cart_**

**Request**: POST /api/cart – add book to cart.

**Request body**:
```json
{ "bookId": 2, "quantity": 1 }
```
**Response body**:
```json
{

  "cart": [

    { "bookId": 2, "name": "Harry Potter", "quantity": 1 }

  ]

}
```
**Request**: GET /api/cart – view cart.

**Response body**:
```json
[

  { "bookId": 2, "name": "Harry Potter", "quantity": 1 }

]
```
**Request**: DELETE /api/cart/{bookId} – remove book from cart.

**Response body**:
```json
[

  { "bookId": 2, "name": "Harry Potter", "quantity": 1 }

]
```


 **_Orders_**

**Request**: POST /api/orders – create order from cart.

**Response body**:
```json
{

  "orderId": 1,

  "status": "created",

  "books": [

    { "bookId": 2, "name": "Harry Potter", "quantity": 1 }

  ]

}
```
**Request**: GET /api/orders – get user’s order history.

**Response body**:
```json
[

  {

    "orderId": 1,

    "status": "created",

    "books": [

    { "bookId": 2, "name": "Harry Potter", "quantity": 1 }

    ]

  }

]
```


**_Static Pages_**

**Request**: GET /api/pages/about – get info about our bookstore.

**Response body**:
```json
{

  "title": "About our bookstore",

  "content": "some info"

}
```

### And here's a little scheme of data base for this website 🤗

<img width="602" height="446" alt="Знімок екрана 2025-09-30 181800" src="https://github.com/user-attachments/assets/b53c8c0a-dc6a-4487-8b51-9a3d5cb0dd9a" />

