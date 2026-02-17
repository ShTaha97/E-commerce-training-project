import profile
from django.urls import path
from . import views, category, brand, product, cartview, profile, wishlist, orders
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


router = DefaultRouter()
# router.register('categories',views.CategoryViewSet, basename='categories')
# router.register('brands',views.BrandViewSet, basename='brands')
# router.register('products',views.ProductViewSet, basename='products')
router.register('cart',cartview.CartViewSet, basename='cart')
router.register('orders',orders.OrderViewSet, basename='orders')
router.register('orders_history',orders.OrderHistoryViewSet, basename='orders_history')
router.register('profile',profile.UserProfileViewSet, basename='profile')
router.register('wish_list',wishlist.WishlistViewSet, basename='wish_list')


urlpatterns = [
    path('categories/', category.Categories.as_view(), name='categories'),
    path('categories/<int:cat_id>/', category.CatDetail.as_view(), name='category_details'), 
    path('categories/search/' , category.CategoreySearch.as_view(), name='categories_search'),
    
    path('brands/', brand.Brands.as_view(), name='brands'),
    path('brands/<int:bra_id>/', brand.BraDetail.as_view(), name='brand_details'),
    path('brands/search/' , brand.BrandSearch.as_view(), name='brands_search'),
    
    path('products/' , product.Products.as_view(), name='products'),
    path('products/<int:por_id>/' , product.ProDetail.as_view(), name='product_details'),
    path('products/search/' , product.ProductSearch.as_view(), name='products_search'),
    
    path('signup/', views.Signup.as_view(), name='signup'),
    path('confirm-email/', views.ConfirmEmail.as_view(), name='confirm-email'),
    path('login/', views.Login.as_view(), name='login'),
    path('login/refresh/', TokenRefreshView.as_view(), name='refresh'),
    path('logout/', views.Logout.as_view(), name='logout'),
]


urlpatterns = urlpatterns + router.urls