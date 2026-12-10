from raid import raid_nutzkapazitaet_gb

def test_beispiel():
    assert raid_nutzkapazitaet_gb(5, 4, 2000) == 6000

def test_raid_0_minimum_drives():
    assert raid_nutzkapazitaet_gb(0, 2, 1000) == 2000
def test_raid_1_minimum_drives():
    assert raid_nutzkapazitaet_gb(1, 2, 1000) == 1000
def test_raid_5_minimum_drives():
    assert raid_nutzkapazitaet_gb(5, 3, 1000) == 2000
def test_raid_6_minimum_drives():
    assert raid_nutzkapazitaet_gb(6, 4, 1000) == 2000
def test_raid_10_minimum_drives():
    assert raid_nutzkapazitaet_gb(10, 4, 1000) == 2000

def test_raid_0_not_enough_drives():
    assert raid_nutzkapazitaet_gb(0, 1, 1000) == -1
def test_raid_1_not_enough_drives():
    assert raid_nutzkapazitaet_gb(1, 1, 1000) == -1
def test_raid_5_not_enough_drives():
    assert raid_nutzkapazitaet_gb(5, 2, 1000) == -1
def test_raid_6_not_enough_drives():
    assert raid_nutzkapazitaet_gb(6, 2, 1000) == -1
def test_raid_10_not_enough_drives():
    assert raid_nutzkapazitaet_gb(10, 2, 1000) == -1

def test_raid_1_odd_number_of_disks():
    assert raid_nutzkapazitaet_gb(1, 3, 1000) == 1000

def test_raid_10_6_disks():
    assert raid_nutzkapazitaet_gb(10, 6, 1000) == 3000
def test_raid_10_5_disks():
    assert raid_nutzkapazitaet_gb(10, 5, 1000) == -1

def test_unknown_raid():
    assert raid_nutzkapazitaet_gb(3, 4, 1000) == -1

def test_drive_0_gb():
    assert raid_nutzkapazitaet_gb(5, 4, 0) == -1
