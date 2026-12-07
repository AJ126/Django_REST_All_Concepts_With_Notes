from rest_framework.pagination import PageNumberPagination

class mypagination(PageNumberPagination):
    page_size = 5
    page_query_param = 'page'
    page_size_query_param = 'num'
    max_page_size = 10
    last_page_strings = ['end']
