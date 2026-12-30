from webera.cli import main

def test_doctrine(capsys):
    assert main(["doctrine"]) == 0
    assert "Prévenir" in capsys.readouterr().out

def test_version(capsys):
    assert main(["version"]) == 0
    assert "2.5.0" in capsys.readouterr().out
