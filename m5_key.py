import time

class M5ChainKey:
    uart_channel = None
    uart_index = None

    UART_HEADER_FRAME = b"\xAA\x55"
    UART_FOOTER_FRAME = b"\x55\xAA"

    def __init__(self, uart_channel, uart_index):
        self.uart_channel = uart_channel
        self.uart_index = uart_index

    def query_state(self):
        return self._query_button(self.uart_index)

    def _query_button(self, index, timeout=0.3):
        cmd = 0xE1
        self._send_frame(index, cmd)

        deadline = time.monotonic() + timeout

        while time.monotonic() < deadline:
            frame = self._read_frame(deadline)
            if frame is None: break

            # E0 is an unsolicited event; keep reading for this query's reply.
            if self._validate_frame(frame, index, cmd):
                return frame[6] == 1

        return None


    def _read_frame(self, deadline):
        buffer = bytearray()

        while time.monotonic() < deadline:
            b = self.uart_channel.read(1)
            if not b: continue

            buffer.extend(b)

            # Discard bytes until the packet header is at the start.
            while len(buffer) >= 2 and buffer[:2] != self.UART_HEADER_FRAME:
                buffer = buffer[1:]

            if len(buffer) < 4:
                continue

            length = buffer[2] | (buffer[3] << 8)
            frame_size = 4 + length + 2

            if len(buffer) < frame_size:
                continue

            frame = bytes(buffer[:frame_size])
            buffer = buffer[frame_size:]

            if frame[-2:] == self.UART_FOOTER_FRAME:
                return frame

        return None

    def _validate_frame(self, frame, index, cmd):
        if len(frame) != 10: return False
        if frame[4] != index: return False
        if frame[5] != cmd: return False

        expected_crc = (frame[4] + frame[5] + frame[6]) & 0xFF

        return frame[7] == expected_crc

    def _send_frame(self, index, cmd):
        crc = (index + cmd) & 0xFF
        request = bytes((
            0xAA, 0x55, 0x03, 0x00,
            index, cmd, crc, 0x55, 0xAA
        ))

        self.uart_channel.write(request)