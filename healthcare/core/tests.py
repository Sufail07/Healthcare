from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from django.contrib.auth import get_user_model
from .models import Patient, Doctor, PatientDoctorMapping

User = get_user_model()


class RegistrationTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/auth/register/'
        self.login_url = '/api/auth/login/'

    def test_register_user(self):
        data = {'name': 'John Doe', 'email': 'john@example.com', 'password': 'testpass123'}
        response = self.client.post(self.register_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        user = User.objects.get()
        self.assertEqual(user.name, 'John Doe')
        self.assertEqual(user.email, 'john@example.com')

    def test_register_duplicate_email(self):
        data = {'name': 'John Doe', 'email': 'john@example.com', 'password': 'testpass123'}
        self.client.post(self.register_url, data, format='json')
        response = self.client.post(self.register_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class LoginTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(name='John Doe', email='john@example.com', password='testpass123')
        self.login_url = '/api/auth/login/'

    def test_login_user(self):
        data = {'email': 'john@example.com', 'password': 'testpass123'}
        response = self.client.post(self.login_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue('access' in response.data)
        self.assertTrue('refresh' in response.data)


class PatientTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(name='John Doe', email='john@example.com', password='testpass123')
        self.client.force_authenticate(user=self.user)
        self.patient_url = '/api/patients/'

    def test_create_patient(self):
        data = {'name': 'Patient One', 'email': 'patient1@example.com', 'date_of_birth': '1990-01-01', 'address': '123 St', 'phone_number': '1234567890'}
        response = self.client.post(self.patient_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Patient.objects.count(), 1)
        patient = Patient.objects.get()
        self.assertEqual(patient.name, 'Patient One')
        self.assertEqual(patient.created_by, self.user)

    def test_list_patients(self):
        Patient.objects.create(name='Patient A', email='a@example.com', created_by=self.user)
        Patient.objects.create(name='Patient B', email='b@example.com', created_by=self.user)
        response = self.client.get(self.patient_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_patient_filtered_by_user(self):
        other_user = User.objects.create_user(name='Other', email='other@example.com', password='testpass123')
        Patient.objects.create(name='Patient A', email='a@example.com', created_by=self.user)
        Patient.objects.create(name='Patient B', email='b@example.com', created_by=other_user)
        response = self.client.get(self.patient_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_patient_detail(self):
        patient = Patient.objects.create(name='Patient A', email='a@example.com', created_by=self.user)
        url = f'/api/patients/{patient.id}/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Patient A')


class DoctorTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(name='John Doe', email='john@example.com', password='testpass123')
        self.client.force_authenticate(user=self.user)
        self.doctor_url = '/api/doctors/'

    def test_create_doctor(self):
        data = {'name': 'Dr. Smith', 'email': 'dr.smith@example.com', 'specialization': 'Cardiology', 'phone_number': '1234567890', 'consultation_fee': 200.00}
        response = self.client.post(self.doctor_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Doctor.objects.count(), 1)

    def test_list_doctors(self):
        Doctor.objects.create(name='Dr. A', email='a@example.com', specialization='Cardiology', phone_number='1234567890', consultation_fee=200.00)
        Doctor.objects.create(name='Dr. B', email='b@example.com', specialization='Neurology', phone_number='0987654321', consultation_fee=300.00)
        response = self.client.get(self.doctor_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_doctor_detail(self):
        doctor = Doctor.objects.create(name='Dr. Smith', email='dr.smith@example.com', specialization='Cardiology', phone_number='1234567890', consultation_fee=200.00)
        url = f'/api/doctors/{doctor.id}/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Dr. Smith')


class MappingTest(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(name='John Doe', email='john@example.com', password='testpass123')
        self.client.force_authenticate(user=self.user)
        self.patient = Patient.objects.create(name='Patient A', email='patient_a@example.com', created_by=self.user)
        self.doctor = Doctor.objects.create(name='Dr. Smith', email='dr.smith@example.com', specialization='Cardiology', phone_number='1234567890', consultation_fee=200.00)
        self.mapping_url = '/api/mappings/'

    def test_create_mapping(self):
        data = {'patient': self.patient.id, 'doctor': self.doctor.id}
        response = self.client.post(self.mapping_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(PatientDoctorMapping.objects.count(), 1)

    def test_list_mappings(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        response = self.client.get(self.mapping_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_list_doctors_by_patient(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        url = f'/api/mappings/patient/{self.patient.id}/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], 'Dr. Smith')

    def test_remove_mapping(self):
        mapping = PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        url = f'/api/mappings/{mapping.id}/delete/'
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(PatientDoctorMapping.objects.count(), 0)

    def test_create_duplicate_mapping_fails(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor)
        data = {'patient': self.patient.id, 'doctor': self.doctor.id}
        response = self.client.post(self.mapping_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)