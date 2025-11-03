

# class Vehicle:

#     total_vehicles = 0

#     def __init__(self,vehicle_id,brand , model , rental_price_per_day , is_rented=False  ):
#         self.vehicle_id = vehicle_id
#         self.brand = brand
#         self.model = model
#         self.rental_price_per_day = rental_price_per_day
#         self.is_rented = is_rented

#         Vehicle.total_vehicles += 1

#     def rent (self):
#         self.is_rented=True
#         if self.is_rented:
#             return "Vehicle is already rented"


#     def return_vehicle(self):
#         self.is_rented=False


#     def calculate_rental_cost(self,days):
#         self.days=days


#         return self.days*self.rental_price_per_day


#     def get_details(self):

#         return f"Vehicle ID: {self.vehicle_id}, Brand: {self.brand}, Model: {self.model}, Rental Price per Day: {self.rental_price_per_day}, Is Rented: {self.is_rented}"




# class Car(Vehicle):

#     def __init__(self, vehicle_id, brand, model,num_doors,  rental_price_per_day=1.0,is_rented=False):
#         super().__init__(vehicle_id, brand, model, rental_price_per_day, is_rented)
#         self.num_doors = num_doors




# class Motorcycle(Vehicle):
#     def __init__(self, vehicle_id, brand, model, engine_cc, rental_price_per_day=0.7, is_rented=False):
#         super().__init__(vehicle_id, brand, model, rental_price_per_day, is_rented)
#         self.engine_cc = engine_cc



# class Truck(Vehicle):
#     def __init__(self, vehicle_id, brand, model, cargo_capacity_tons, rental_price_per_day=1.5, is_rented=False):
#         super().__init__(vehicle_id, brand, model, rental_price_per_day, is_rented)
#         self.cargo_capacity_tons = cargo_capacity_tons



# # Create vehicles
# car = Car("V001", "Toyota", "Camry", 50, 4)
# motorcycle = Motorcycle("V002", "Harley", "Street 750", 40, 750)
# truck = Truck("V003", "Ford", "F-150", 80, 2.5)



# # Rent a vehicle
# car.rent()
# print(car.is_rented) # Output: True

# # Calculate rental cost
# cost = car.calculate_rental_cost(5)
# print(f"Rental cost for 5 days: ${cost}")
# # Output: Rental cost for 5 days: $250.0

# # Get details
# print(motorcycle.get_details())
# # Output: Motorcycle - Harley Street 750 (750cc) -
# # ID: V002 - $40/day - Available




# # Try to rent already rented vehicle car.rent()

# print(car.rent())

# # Output: Vehicle is already rented

# # Return vehicle
# car.return_vehicle()
# print(car.is_rented) # Output: False



# # Check total vehicles
# print(f"Total vehicles: {Vehicle.total_vehicles}")
# # Output: Total vehicles: 3




################################################################################################################################





# answer 2


# class CustomRange:

#     def __init__(self, stop, start=0, step=1):
#         self.start = start
#         self.stop = stop
#         self.step = step




#         # if not self.start:
#         #     self.start = 0
#         # if not self.step:
#         #     self.step = 1
        
            
#         #     #reverse
#         # if self.start >self.stop :
                
#         #         v=self.start
#         #         self.start = self.stop
#         #         self.stop = v
#         #         self.step = self.step*-1

#     def __iter__(self):
#         self.current = self.start
#         return self

#     def __next__(self):
        
#         # if self.current < self.stop:
#         #     value = self.current
#         #     self.current += self.step
#         #     return value
        
#         if self.current < self.stop and self.step > 0:
#             value = self.current
#             self.current += self.step
#             return value
        
#         elif self.current > self.stop and self.step < 0:
#             value = self.current
#             self.current += self.step
#             return value
#         # elif self.current > self.stop:
#         #     value = self.current
#         #     self.current += self.step
#         #     return value
#         else:
#             raise StopIteration

#     def reset(self):
#         self.current = self.start









# class EvenNumbers:
#     def __init__(self, start, stop, step=2):
#         self.start = start if start % 2 == 0 else start + 1
#         self.stop = stop
#         self.step = step
        
#         if not self.start:
#             self.start = 0
#         if not self.step:
#             self.step = 1


#     def __iter__(self):
#         self.current = self.start
#         return self

#     def __next__(self):
#         if self.current < self.stop:
#             value = self.current
#             self.current += 2
#             return value
#         raise StopIteration






# # Basic usage
# print("Custom Range 0 to 10:")
# for num in CustomRange(10):
#     print(num, end=" ")
# # Output: 0 1 2 3 4 5 6 7 8 9



# print("\n\nCustom Range 5 to 15, step 2:")
# for num in CustomRange(start=5, stop=15, step=2):
#     print(num, end=" ")
# # Output: 5 7 9 11 13

####################################

# print("\n\nCustom Range 10 to 0, step -2:")
# for num in CustomRange(start=10, stop=0, step= -2):
#     print(num, end=" ")
# # Output: 10 8 6 4 2

####################################

# print("\n\nFloat step - 0 to 2, step 0.5:")
# for num in CustomRange(start=0, stop=2, step=0.5):
#     print(num, end=" ")
# # Output: 0 0.5 1.0 1.5




# print("\n\nEven Numbers 1 to 20:")
# for num in EvenNumbers(start=1, stop=20):
#     print(num, end=" ")
# # Output: 2 4 6 8 10 12 14 16 18



# # Test reset
# print("\n\nTest Reset:")
# my_range = CustomRange(3)
# for num in my_range:
#     print(num, end=" ")
# print()
# my_range.reset()
# for num in my_range:
#     print(num, end=" ")
# # Output: 0 1 2
# # 0 1 2



###############################################################################################################################



# answer 3


# def generator_function(f):

#     with open(f, 'r') as file:
        
#         # file.readline()  # Skip header line
#         for line in file:
#             yield line.strip()


# def filter_lines(lines, keyword):
#     for line in lines:
#         if keyword in line:
#             yield line

# def strip_lines(lines):
#     for line in lines:
#         yield line.strip()



# def number_lines(lines):
#     counter = 0
#     for i in lines:
#         counter += 1
#         yield f"{counter}-{i}"


# def chunk_lines(lines, chunk_size):
#     chunk = []
#     for line in lines:
#         chunk.append(line)
#         if len(chunk) == chunk_size:
#             yield chunk
#             chunk = []
    


# print("All lines:")
# for line in generator_function('test.txt'):
#     print(repr(line))


# print("\nFiltered lines (containing 'Python'):")
# lines = generator_function('test.txt')
# filtered = filter_lines(lines, 'Python')
# stripped = strip_lines(filtered)
# for line in stripped:
#     print(line)





# print("\nNumbered lines:")
# lines = generator_function('test.txt')
# stripped = strip_lines(lines)
# numbered = number_lines(stripped)
# for line in numbered:
#     print(line)




# print("\nChunked lines (size 2):")
# lines = generator_function('test.txt')
# stripped = strip_lines(lines)
# chunked = chunk_lines(stripped, 3)
# for chunk in chunked:
#     print(chunk)




#####################################################################################################


# answer 4

import time
import functools



# def timer_decorator(func):
    
#     def wrapper_timer(*args, **kwargs):
#         start_time = time.time()
#         result = func(*args, **kwargs)
#         end_time = time.time()
#         elapsed_time = end_time - start_time
#         print(f"Function '{func.__name__}' executed in {elapsed_time:.4f} seconds")
#         return result
#     return wrapper_timer




# @timer_decorator
# def slow_function(n):
#     time.sleep(n)
#     return f"Slept for {n} seconds"


# result = slow_function(2)


# print(result)


# def logger(func):
#     @functools.wraps(func)
#     def wrapper_logger(*args, **kwargs):
#         print(f"Calling function '{func.__name__}' with arguments {args} and keyword arguments {kwargs}")
#         result = func(*args, **kwargs)
#         print(f"Function '{func.__name__}' returned {result}")
#         return result
#     return wrapper_logger




# @logger
# def add(a, b):
#     return a + b
# result = add(5, 3)


# def count_calls(func):
#     @functools.wraps(func)
#     def wrapper_count_calls(*args, **kwargs):
#         wrapper_count_calls.call_count += 1
#         print(f"Function '{func.__name__}' has been called {wrapper_count_calls.call_count} times")
#         return func(*args, **kwargs)
#     wrapper_count_calls.call_count = 0
#     return wrapper_count_calls



# @count_calls
# def greet(name):
#     return f"Hello, {name}!"

# greet("Alice")
# greet("Bob")
# greet("Charlie")
# print(f"Total calls: {greet.call_count}")

# # greet("Charlie")
# # print(f"Total calls: {greet.call_count}")



# def debug(func):
#     @functools.wraps(func)
#     def wrapper_debug(*args, **kwargs):
#         args_repr = [repr(a) for a in args]
#         kwargs_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
#         signature = ", ".join(args_repr + kwargs_repr)
#         print(f"Calling {func.__name__}(\n args:({signature})")
#         result = func(*args, **kwargs)
#         print(f"{func.__name__!r} returned {result!r}")
#         return result
#     return wrapper_debug

# @debug
# def calculate_average(numbers):
#     return sum(numbers) / len(numbers)
# result = calculate_average([10, 20, 30, 40])



#####################################################################################################



# answer 5


class Product:
    def __init__(self, product_id, name, price, stock, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category

    def add_stock(self, amount):
        self.stock += amount

    def reduce_stock(self, amount):
        self.stock -= amount

    def apply_discount(self, percentage):
        self.price -= self.price * (percentage / 100)


    @property
    def is_available(self):
        return self.stock > 0
    
    def __str__(self):
        return f"{self.name} (ID: {self.product_id}) - {self.price:.2f} EGP [Stock: {self.stock}]"


    def __repr__(self):
        return f"Product({self.product_id}, {self.name!r}, {self.price}, {self.stock}, {self.category!r})"

    def __eq__(self, other):
        if isinstance(other, Product):
            return self.product_id == other.product_id
        return False






class Review:
    def __init__(self, user, rating, comment):
        self.user = user
        self.rating = rating
        self.comment = comment

    def is_positive():
        return self.rating >= 4
    

class ProductWithReviews(Product):
    def __init__(self, product_id, name, price, stock, category, reviews=None):
        super().__init__(product_id, name, price, stock, category)
        self.reviews = reviews

    def add_review(self, review):
        self.reviews.append(review)

    def average_rating(self):
        if not self.reviews:
            return 0
        total = sum(review.rating for review in self.reviews)
        return total / len(self.reviews)

    def get_review_summary():
        summary = {"positive": 0, "negative": 0}
        for review in self.reviews:
            if review.is_positive():
                summary["positive"] += 1
            else:
                summary["negative"] += 1
        return summary
    

laptop = ProductWithReviews("P001", "Gaming Laptop",
1200, 10, "Electronics")
mouse = ProductWithReviews("P002", "Wireless Mouse",
25, 50, "Accessories")
print(laptop)



print(f"Laptop available: {laptop.is_available}")


