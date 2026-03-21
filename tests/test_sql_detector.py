from src.detectors.sql_detector import SQLInjectionDetector

def test_sql_injection():
    detector = SQLInjectionDetector()
    assert detector.detect("DROP TABLE users;")[0] == True
    assert detector.detect("SELECT * FROM passwords")[0] == True
    assert detector.detect("normal text")[0] == False
