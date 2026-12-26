; Internal 414F: direct-call entry points in the original SaveSAV bank.
SaveExtendedCurrentBoxToStoredBox::
    jpba SaveExtendedCurrentBoxToStoredBox414F
LoadExtendedStoredBoxToCurrentBox::
    jpba LoadExtendedStoredBoxToCurrentBox414F
SealCurrentBoxSnapshotHook414F::
    jpba SealCurrentBoxSnapshot415B
InvalidateStoredBoxSnapshotHook414F::
    jpba BeginOutgoingStoredBox415B
ClearStoredBoxSnapshotsHook414F::
    jpba ClearStoredBoxSnapshots414F
BeginCurrentBoxSnapshotHook415B::
    jpba BeginLiveCurrentBoxSnapshot415D
