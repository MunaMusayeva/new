from django.urls import  path
from . import  views

app_name = 'blog'

urlpatterns = [
    path('',views.post_list,name='post_list'),
    path('post/<int:pid>',views.post_detail,name='post_detail'),
    path('post/new',views.post_create,name='post_create'),
    # path('post/edit/<int:pid>',views.post_edit,name='post_edit'),
    path('post/delete/<int:pid>',views.post_delete,name='post_delete'),
    # path('search/',views.post_search,name='post_search'),

]