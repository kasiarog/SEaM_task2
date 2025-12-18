# Supermarket Receipt in [Python](https://www.python.org/)

## Setup

* Have Python installed
* Clone the repository
* On the command line, enter the `SupermarketReceipt-Refactoring-Kata/python` directory
* On the command line, install requirements, e.g. on the`python -m pip install -r requirements.txt`

## Running Tests

On the command line, enter the `SupermarketReceipt-Refactoring-Kata/python` directory and run

```
python -m unittest
```

## Optional: Running [TextTest](https://www.texttest.org/) Tests

Install TextTest according to the [instructions](https://www.texttest.org/index.html#getting-started-with-texttest) (platform specific).

On the command line, enter the `SupermarketReceipt-Refactoring-Kata/python` directory and run

```
texttest -a sr -d .
```



## Tests
## Refactor
#### This refactor was carried out gradually, so the description may be slightly outdated - it shows the changes on a timeline
1. Too long method `shopping_cart.handle_offers()` - splitted it to model_objects.Offer.calculate_discount() method. 
   _Disclaimer: This was done at first, when there was no differentiating between model files and classes._
   Within this method:
   - unnecessary if statements - I combined them to fit logically and then separated into subclasses
   - irrelevant variable names: `x` -> `group_size`, `quantity_as_int` -> `quantity`, `number_of_x` -> `groups_amount`
2. Confusing `ShoppingCart` class argument purpose called `argument`
   - the name is misleading, therefore it has evolved into two separate arguments, which are more descriptive: `argument` -> `amount`, `percent`
   - the usage is different depending on the used parameters 
3. I separated a big god class `Offer` which stood for a lot of offers. Instead I splitted it into separate classes, each responsible for one type of offer. 
For this purpose I added the `choose_offer_type()` helper function.
4. File structure changed s lot:
   - `app` folder - contains the basic functionality of the application
   - `app.models` folder - contains models that were previously stored in `model_objects`
   - `app.utils` folder - for helper functions and classes. It contains receipt printing class.