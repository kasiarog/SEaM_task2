# Supermarket Receipt in [Python](https://www.python.org/)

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
5. In order to provide a clean code I used `ruff` linter.

## Feature 1. - Discounted bundles 
To add this feature, it was necessary to make several changes to the code - not just only adding the feature.
1. Mainly, the way of passing a product within the offers. Now the product appears as a member of a tuple variable. The whole parameter can store more products,
which is necessary to organise a Bundle Offer.
2. The same happened with `product_quantities` in `Offer.calculate_discount()` - now it gives access to a needed quantity from a dictionary of products. 
3. Moreover, parameter `unit_price` in `calculate_discount()` was changed to `catalog`. This allowed to download the entire catalog and the unit_price values 
for the desired products, not just one.

If it comes to a new feature there has been some changes:
 - In `app.models.offer_types.py` I added a new type `BundleOffer(Offer)`. It implements the new logic and the Receipt printing specifics. It implements its
specification of a `calculate_discount()` method.
 - This special offer uses a `percent` argument in `Teller.add_special_offer()`, but in case it wasn't needed I added a third option without any parameter.


## Feature 2. - Coupon-based discounts
## Feature 3. - Loyalty program