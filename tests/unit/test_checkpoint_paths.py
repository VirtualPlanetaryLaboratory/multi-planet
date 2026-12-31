"""Check that the last field, not a word in the path, is the status."""

import multiprocessing as mp

from multiplanet import mpstatus, multiplanet


def test_checkpoint_round_trip_with_spaces(tmp_path):
    checkpoint = tmp_path / ".sims"
    folder = str(tmp_path / "vpl  research" / "trial 1")
    lock = mp.Lock()
    multiplanet.CreateCP(checkpoint, "vspace.in", [folder])

    assert multiplanet.fnGetNextSimulation(checkpoint, lock) == folder
    multiplanet.fnMarkSimulationFailed(checkpoint, folder, lock)
    assert multiplanet.fnGetNextSimulation(checkpoint, lock) == folder
    multiplanet.fnRequeueOrphanedSimulations(checkpoint, lock)
    assert multiplanet.fnGetNextSimulation(checkpoint, lock) == folder
    multiplanet.fnMarkSimulationComplete(checkpoint, folder, lock)

    assert f"{folder} 1" in checkpoint.read_text().splitlines()
    assert multiplanet.fiCountTotalSimulations(checkpoint) == 1
    assert multiplanet.fiCountIncompleteSimulations(checkpoint) == 0


def test_resume_and_report_with_spaces(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    folder = str(tmp_path / "vpl research" / "trial")
    checkpoint = tmp_path / ".sims"
    checkpoint.write_text(
        "Vspace File: /vpl research/vspace.in\n"
        "Total Number of Simulations: 1\n"
        f"{folder} 0\n"
        "THE END\n"
    )
    (tmp_path / "vspace.in").write_text("sSrcFolder .\nsDestFolder sims\n")

    assert mpstatus.mpstatus("vspace.in") == 1
    report = capsys.readouterr().out
    assert "completed: 0" in report
    assert "in progress: 1" in report

    multiplanet.ReCreateCP(
        checkpoint, "vspace.in", False, [folder], "sims", False
    )
    assert multiplanet.fiCountIncompleteSimulations(checkpoint) == 1
    assert multiplanet.fnGetNextSimulation(checkpoint, mp.Lock()) == folder
