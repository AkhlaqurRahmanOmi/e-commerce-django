from django.db import models

# Create your models here.

class Promotion (models.Model):
    description = models.CharField(max_length=255)
    discount = models.FloatField()
    # products it's only when we use

class Product (models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    slug = models.SlugField()
    price = models.DecimalField(max_digits=5, decimal_places=3)
    inventory = models.IntegerField()
    last_update= models.DateTimeField(auto_now=True)
    collection = models.ForeignKey("Collection",on_delete=models.PROTECT)
    # promotions = models.ManyToManyField(Promotion, related_name='products')
    promotions = models.ManyToManyField(Promotion)


class Customer (models.Model):
    givenName = models.CharField(max_length=100)
    lastName = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=12)
    birthDate = models.DateField(null=True)
    MEMBERSHIP_BRONZE = 'B'
    MEMBERSHIP_GOLD = 'G'
    MEMBERSHIP_SILVER = 'S'
    MEMBERSHIP_CHOICE = [
        (MEMBERSHIP_BRONZE, 'Bronze'),
        (MEMBERSHIP_SILVER, 'Silver'),
        (MEMBERSHIP_GOLD, 'Gold'),
    ]
    membership = models.CharField(max_length=1,choices=MEMBERSHIP_CHOICE,default=MEMBERSHIP_BRONZE)
    # class Meta:
    #     db_table = 'store_customers'
    #     indexes = [
    #         models.Index(fields=['lastName', 'firstName'])
    #     ]

class Order (models.Model):
    placed_at = models.DateTimeField(auto_now_add=True)
    PAYMENT_STATUS_PENDING='P'
    PAYMENT_STATUS_COMPLETED='C'
    PAYMENT_STATUS_FAILED='F'
    PAYMENT_STATUS_CHOICE = [
        (PAYMENT_STATUS_PENDING, 'Pending'),
        (PAYMENT_STATUS_FAILED, "Failed"),
        (PAYMENT_STATUS_COMPLETED, "Completed")
    ]
    payment_status = models.CharField(max_length=1, choices=PAYMENT_STATUS_CHOICE, default=PAYMENT_STATUS_PENDING)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)

class OrderItem(models.Model):
    order= models.ForeignKey(Order, on_delete=models.PROTECT)
    product =models.ForeignKey(Product, on_delete=models.PROTECT)
    quntity = models.PositiveIntegerField()
    unit_price= models.DecimalField(max_digits=5,decimal_places=3)

class Cart(models.Model):
    created_at= models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    cart =models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product,  on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
class Adress(models.Model):
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    zipCode= models.CharField(max_length=20, null=True)
    # customer = models.OneToOneField(
    #     Customer, on_delete=models.CASCADE,primary_key=True
    # ) # one-to-one relation and for the primary_key=true the one customer can only have one adress
    customer = models.ForeignKey( Customer, on_delete=models.CASCADE) #one-to-many relation

class Collection(models.Model):
    title = models.CharField(max_length=255)
    feature_product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, related_name='+')
