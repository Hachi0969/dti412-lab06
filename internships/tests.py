from django.contrib.auth.models import Group
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

URL = '/api/v1/internships/'


class InternshipApiTests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user('stu', 'stu@example.com', 'x')
        self.user.groups.add(Group.objects.create(name='Student'))
        self.client.force_authenticate(self.user)
        self.body = {'company_name': 'Acme', 'position': 'Intern',
                     'start_date': '2027-06-01', 'end_date': '2027-08-01'}

    def test_crud_and_nested_student(self):
        created = self.client.post(URL, self.body, format='json')
        self.assertEqual(created.status_code, 201)
        self.assertEqual(created.data['student'],
                         {'username': 'stu', 'email': 'stu@example.com', 'role': 'Student'})
        detail = f"{URL}{created.data['id']}/"
        self.assertEqual(self.client.get(detail).status_code, 200)
        self.assertEqual(self.client.put(detail, self.body, format='json').status_code, 200)
        self.assertEqual(self.client.delete(detail).status_code, 204)

    def test_status_filter(self):
        self.client.post(URL, self.body, format='json')
        self.assertEqual(len(self.client.get(URL + '?status=APPROVED').data), 0)
        self.assertEqual(len(self.client.get(URL + '?status=PENDING').data), 1)

    def test_dates_validated(self):
        same_day = dict(self.body, end_date=self.body['start_date'])
        self.assertEqual(self.client.post(URL, same_day, format='json').status_code, 400)
        created = self.client.post(URL, self.body, format='json')
        patch = self.client.patch(f"{URL}{created.data['id']}/", {'end_date': '2020-01-01'}, format='json')
        self.assertEqual(patch.status_code, 400)
