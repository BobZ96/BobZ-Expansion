import struct
import unittest
import xml.etree.ElementTree as ET

import cri_utf
import trilha_fl27 as menu


def table(rows):
    cols = []
    for key, value in rows[0].items():
        kind = {str: 10, bytes: 11, int: 4}[type(value)]
        cols.append([key, kind, 0x50 | kind, None])
    return cri_utf.build(cri_utf.Utf("Example", cols, rows))


class Check(unittest.TestCase):
    def test_graph(self):
        slots = range(2)
        template = table([dict(
            CueTable=table([dict(CueId=i, ReferenceIndex=i, Length=1) for i in slots]),
            CueNameTable=table([dict(CueName="BGM0_LIC_MENU_" + key, CueIndex=i)
                                for i, key in enumerate(["01", "SNA"])]),
            WaveformTable=table([dict(StreamAwbId=i, NumSamples=1) for i in slots]),
            SynthTable=table([dict(ReferenceItems=struct.pack(">HH", 1, i)) for i in slots]),
            TrackEventTable=table([dict(Command=struct.pack(">HBHH", 2000, 4, 2, i))
                                   for i in slots]),
            TrackTable=table([dict(EventIndex=i) for i in slots]),
            SequenceTable=table([dict(TrackIndex=struct.pack(">H", i)) for i in slots]),
            GlobalAisacReferenceTable=table([{}]),
            StreamAwbAfs2Header=table([dict(Header=b"old")]),
            StreamAwbHash=table([dict(Hash=b"old")]),
        )])
        result = cri_utf.parse(menu.acb(template, [48000, 24000], 3, b"header", b"digest"))
        names = menu.sub(result, "CueNameTable").rows
        self.assertEqual([row["CueIndex"] for row in names], [0, 2, 1])
        self.assertEqual([row["Length"] for row in menu.sub(result, "CueTable").rows],
                         [1000, 1, 500])
        self.assertEqual([row["StreamAwbId"] for row in menu.sub(result, "WaveformTable").rows],
                         [0, 2, 1])
        self.assertEqual(menu.sub(result, "StreamAwbHash").rows[0]["Hash"], b"digest")

    def test_bank(self):
        header, bank = menu.awb([b"alpha", b"beta"])
        self.assertTrue(bank.startswith(header))
        self.assertEqual(menu.awb_arquivos(bank), {0: b"alpha", 1: b"beta"})

    def test_playlist(self):
        ref = ('<Root><CueList><Label Id="7" Offset="1" RemainTimeForFadeoutStart="1" '
               'FadeoutTime="2" FadeoutWaitTime="3"/></CueList><RegionTopBgm/></Root>')
        playlist = menu.playlist(ref, [("A & B", chr(233) * 45)])
        label = ET.fromstring(playlist).find("CueList/Label")
        self.assertEqual(label.get("Artist"), "A & B")
        self.assertLessEqual(len(label.get("Title").encode()), 63)


if __name__ == "__main__":
    unittest.main()
