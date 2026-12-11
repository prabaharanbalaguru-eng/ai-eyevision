from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get('/health').json()['status'] == 'ok'

def test_dataset_governance_default():
    data = client.get('/api/v1/dataset/status').json()
    assert data['training_enabled_by_default'] is False
    assert data['clinical_status'] == 'not_validated'

def test_screening_abstains_by_default():
    response = client.post('/api/v1/screenings', json={
        'image_id': 'img-1', 'modality': 'fundus', 'consent_record_id': 'consent-1'
    })
    assert response.status_code == 200
    assert response.json()['status'] == 'abstained'
    assert response.json()['diagnosis_provided'] is False
