from django.contrib.auth.hashers import make_password, check_password
from django.db.models import Sum
from django.shortcuts import render,redirect
from myapp1.models import User,Product,Category,Cart,CartItem,Order,OrderItem,Payment
from myapp1.forms import Registration_Form,Login_Form,Product_Form,Category_Form,Checkout_Form
# Create your views here.

def Home(request):

    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    return render(
        request,
        'home.html',
        {'user': user}
    )

#customer module
#registaration view
def Registration(request):
    if request.method == "POST":
        form = Registration_Form(request.POST)

        if form.is_valid():
            user = form.save(commit=False)

            user.password = make_password(
                form.cleaned_data['password']
            )

            user.save()

            return redirect('login')

    else:
        form = Registration_Form()

    return render(
        request,
        'registration.html',
        {'form': form}
    )
#login view
def Login(request):
    if request.method == "POST":
        form = Login_Form(request.POST)

        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')

            user = User.objects.filter(email=email).first()

            if user and check_password(password, user.password):

                if user.is_blocked:
                    form.add_error(
                        None,
                        "Your account has been blocked by admin."
                    )
                else:
                    # Remove any existing admin session
                    request.session.pop('admin_id', None)

                    # Create customer session
                    request.session['user_id'] = user.id

                    return render(
                        request,
                        'home.html',
                        {'user': user}
                    )

            else:
                form.add_error(
                    None,
                    "Invalid email or password"
                )

    else:
        form = Login_Form()

    return render(
        request,
        'login.html',
        {'form': form}
    )

#Add product view
def Add_Product(request):
    if request.method=="POST":
        form=Product_Form(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'home.html')
    else:
        form=Product_Form()
    return render(request,'add_product.html',{'form':form})

#Product list view
def Product_List(request):

    search = request.GET.get('search')
    category = request.GET.get('category')

    products = Product.objects.all()

    if search:
        products = products.filter(
            name__icontains=search
        )

    if category:
        products = products.filter(
            category__name=category
        )

    categories = Category.objects.all()

    return render(
        request,
        'product_list.html',
        {
            'products': products,
            'categories': categories,
            'search': search,
            'selected_category': category
        }
    )

#product detail view
def Product_Detail(request,product_id):
    product=Product.objects.get(id=product_id)
    return render(request,'product_detail.html',{'product':product})

#update product view
def Update_Product(request,product_id):
    product=Product.objects.get(id=product_id)
    if request.method=="POST":
        form=Product_Form(request.POST,instance=product)
        if form.is_valid():
            form.save()
            return render(request,'product_list.html')
    else:
        form=Product_Form(instance=product)
    return render(request,'update_product.html',{'form':form})

#delete product view
def Delete_Product(request,product_id):
    product=Product.objects.get(id=product_id)
    product.delete()
    return render(request,'product_list.html')

#add to cart view
def Add_To_Cart(request, product_id):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    if user.is_blocked:
        return redirect('login')

    product = Product.objects.get(id=product_id)

    cart, created = Cart.objects.get_or_create(user=user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('view_cart')

#view cart
def View_Cart(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.filter(id=user_id).first()

    if user is None:
        request.session.flush()
        return redirect('login')

    cart, created = Cart.objects.get_or_create(user=user)

    cart_items = CartItem.objects.filter(cart=cart)

    total_amount = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    return render(
        request,
        'cart.html',
        {
            'cart_items': cart_items,
            'total_amount': total_amount
        }
    )

#update cart item quantity
def Update_Cart_Item(request, cart_item_id):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    cart_item = CartItem.objects.get(
        id=cart_item_id,
        cart__user=user
    )

    if request.method == "POST":
        quantity = request.POST.get('quantity')

        if quantity and int(quantity) > 0:
            cart_item.quantity = int(quantity)
            cart_item.save()

            return redirect('view_cart')

    return render(
        request,
        'update_cart_item.html',
        {'cart_item': cart_item}
    )

#delete cart item
def Delete_Cart_Item(request, cart_item_id):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    cart_item = CartItem.objects.get(
        id=cart_item_id,
        cart__user=user
    )

    cart_item.delete()

    return redirect('view_cart')
#checkout view
def CheckOut(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    cart, created = Cart.objects.get_or_create(user=user)

    cart_items = CartItem.objects.filter(cart=cart)

    if not cart_items.exists():
        return redirect('view_cart')

    total_amount = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    if request.method == "POST":
        form = Checkout_Form(request.POST)

        if form.is_valid():
            order = form.save(commit=False)

            order.user = user
            order.total_amount = total_amount
            order.status = "pending"

            order.save()

            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity
                )

            cart_items.delete()

            return render(
                request,
                'order_success.html',
                {'order': order}
            )

    else:
        form = Checkout_Form()

    return render(
        request,
        'checkout.html',
        {
            'form': form,
            'total_amount': total_amount
        }
    )

#my orders view
def My_Orders(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    orders = Order.objects.filter(user=user)

    return render(
        request,
        'my_orders.html',
        {'orders': orders}
    )

#track order view
def Track_Order(request, order_id):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    order = Order.objects.get(
        id=order_id,
        user=user
    )

    return render(
        request,
        'track_order.html',
        {'order': order}
    )

#payment view
def Payment_View(request, order_id):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    order = Order.objects.get(
        id=order_id,
        user=user
    )

    # Check whether payment already exists
    if Payment.objects.filter(order=order).exists():
        return render(
            request,
            'payment_success.html',
            {'order': order}
        )

    if request.method == "POST":
        payment_method = request.POST.get('payment_method')

        if payment_method not in dict(Order.PAYMENT_CHOICES):
            return render(
                request,
                'payment.html',
                {'order': order}
            )

        if payment_method == "cod":
            payment_status = "pending"
        else:
            payment_status = "completed"

        Payment.objects.create(
            order=order,
            amount=order.total_amount,
            payment_method=payment_method,
            status=payment_status
        )

        order.payment_method = payment_method
        order.save()

        return render(
            request,
            'payment_success.html',
            {'order': order}
        )

    return render(
        request,
        'payment.html',
        {'order': order}
    )
#Admin module
#Admin login view
def Admin_Login(request):
    if request.method == "POST":
        form = Login_Form(request.POST)

        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')

            admin = User.objects.filter(
                email=email,
                role="admin"
            ).first()

            if admin and check_password(password, admin.password):

                if admin.is_blocked:
                    form.add_error(
                        None,
                        "This admin account has been blocked."
                    )
                else:
                    # Remove customer session
                    request.session.pop('user_id', None)

                    # Create admin session
                    request.session['admin_id'] = admin.id

                    return redirect('admin_dashboard')

            else:
                form.add_error(
                    None,
                    "Invalid admin email or password"
                )

    else:
        form = Login_Form()

    return render(
        request,
        'admin_login.html',
        {'form': form}
    )

#Admin dashboard view
def Admin_Dashboard(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    return render(
        request,
        'admin_dashboard.html',
        {'admin': admin}
    )
#Add category view
def Add_Category(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    if request.method == "POST":
        form = Category_Form(request.POST)

        if form.is_valid():
            form.save()
            return redirect('category_list')

    else:
        form = Category_Form()

    return render(
        request,
        'add_category.html',
        {'form': form}
    )

#category list view
def Category_List(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    categories = Category.objects.all()

    return render(
        request,
        'category_list.html',
        {'categories': categories}
    )

#update category view
def Update_Category(request, category_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    category = Category.objects.get(id=category_id)

    if request.method == "POST":
        form = Category_Form(
            request.POST,
            instance=category
        )

        if form.is_valid():
            form.save()
            return redirect('category_list')

    else:
        form = Category_Form(instance=category)

    return render(
        request,
        'update_category.html',
        {'form': form}
    )

#delete category view
def Delete_Category(request, category_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    category = Category.objects.get(id=category_id)
    category.delete()

    return redirect('category_list')
#Add product view
def Admin_Add_Product(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    if request.method == "POST":
        form = Product_Form(request.POST)

        if form.is_valid():
            form.save()
            return redirect('product_list')

    else:
        form = Product_Form()

    return render(
        request,
        'add_product.html',
        {'form': form}
    )

#Admin product list view
def Admin_Product_List(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    # Get search and category values
    search = request.GET.get('search')
    category = request.GET.get('category')

    # Get all products
    products = Product.objects.all()

    # Search by product name
    if search:
        products = products.filter(
            name__icontains=search
        )

    # Filter by category
    if category:
        products = products.filter(
            category__name=category
        )

    # Get all categories for dropdown
    categories = Category.objects.all()

    return render(
        request,
        'admin_product_list.html',
        {
            'products': products,
            'categories': categories,
            'search': search,
            'selected_category': category
        }
    )
#Admin update product view
def Admin_Update_Product(request, product_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    product = Product.objects.get(id=product_id)

    if request.method == "POST":
        form = Product_Form(
            request.POST,
            instance=product
        )

        if form.is_valid():
            form.save()
            return redirect('product_list')

    else:
        form = Product_Form(instance=product)

    return render(
        request,
        'update_product.html',
        {'form': form}
    )

#Admin delete product view
def Admin_Delete_Product(request, product_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    product = Product.objects.get(id=product_id)
    product.delete()

    return redirect('product_list')

#Admin User List view
def Admin_User_List(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    users = User.objects.filter(role='customer')

    return render(
        request,
        'user_list.html',
        {'users': users}
    )

#Block User view
def Block_User(request, user_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    user = User.objects.get(
        id=user_id,
        role='customer'
    )

    user.is_blocked = True
    user.save()

    return redirect('user_list')

#Unblock User view
def Unblock_User(request, user_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    user = User.objects.get(
        id=user_id,
        role='customer'
    )

    user.is_blocked = False
    user.save()

    return redirect('user_list')

#Admin Order List view
def Admin_Order_List(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    orders = Order.objects.all()

    return render(
        request,
        'order_list.html',
        {'orders': orders}
    )

#Admin Update Order Status view
def Admin_Update_Order_Status(request, order_id):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    order = Order.objects.get(id=order_id)

    if request.method == "POST":
        status = request.POST.get('status')

        if status not in dict(Order.STATUS_CHOICES):
            return render(
                request,
                'update_order_status.html',
                {'order': order}
            )

        order.status = status
        order.save()

        return redirect('order_list')

    return render(
        request,
        'update_order_status.html',
        {'order': order}
    )

#Admin report view
def Admin_Report(request):
    admin_id = request.session.get('admin_id')

    if not admin_id:
        return redirect('admin_login')

    admin = User.objects.filter(
        id=admin_id,
        role='admin'
    ).first()

    if not admin:
        request.session.flush()
        return redirect('admin_login')

    orders = Order.objects.all()

    total_sales = sum(
        order.total_amount
        for order in orders
    )

    total_orders = orders.count()

    top_products = OrderItem.objects.values(
        'product__name'
    ).annotate(
        total_quantity=Sum('quantity')
    ).order_by('-total_quantity')

    return render(
        request,
        'report.html',
        {
            'total_sales': total_sales,
            'total_orders': total_orders,
            'top_products': top_products
        }
    )

#logout view
def Logout(request):
    request.session.flush()
    return redirect('login')

#Admin logout view
def Admin_Logout(request):
    request.session.flush()
    return redirect('admin_login')