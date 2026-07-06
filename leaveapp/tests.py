from django.test import TestCase

class LeaveAppTests(TestCase):
    def test_searchleave_view_loads(self):
        response = self.client.get('/employee_login/searchleave/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Search Leave')

    def test_searchleaveprocess_post_returns_search_page(self):
        response = self.client.post('/searchleaveprocess/', {'text1': '123'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No matching records found')

    def test_managerlogin_view_loads(self):
        response = self.client.get('/manager_login/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Manager Login')

    def test_managerloginprocess_post_succeeds(self):
        response = self.client.post('/managerloginprocess/', {'text1': 'manager', 'text2': 'manager123'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'manageradminlogin')
