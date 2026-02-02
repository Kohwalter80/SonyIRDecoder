from saleae.analyzers import HighLevelAnalyzer, AnalyzerFrame

class Hla(HighLevelAnalyzer):
    # No settings (Automatic detection for 12/15/20 bits)
    
    result_types = {
        'sony_packet': {
            # Updated format to display both RAW values
            'format': 'CMD: {{data.cmd}} | ADDR: {{data.addr}} | Bits: {{data.count}} | LSB: {{data.hex_lsb}} | MSB: {{data.hex_msb}}'
        }
    }

    def __init__(self):
        self.last_time = None
        self.packet_start_time = None
        self.bits = []

    def decode(self, frame: AnalyzerFrame):
        current_time = frame.start_time
        # Simple Parallel (Dual Edge): 0 = Pulse Start (Low), 1 = Pulse End (High)
        pin_value = frame.data['data']

        if self.last_time is None:
            self.last_time = current_time
            return

        duration = float(current_time - self.last_time)

        # --- RISING EDGE EVENT (End of Low Pulse -> Start of High Space) ---
        # We measure the bit width here
        if pin_value == 1:
            
            # Start Bit (~2.4ms)
            if 0.0022 < duration < 0.0026:
                self.bits = [] 
                # The packet starts EXACTLY where this pulse began (self.last_time)
                # This fixes the issue of missing the first frame.
                self.packet_start_time = self.last_time
                
            # Bit 1 (~1.2ms)
            elif 0.0010 < duration < 0.0014:
                self.bits.append(1)
                
            # Bit 0 (~0.6ms)
            elif 0.0004 < duration < 0.0008:
                self.bits.append(0)

        # --- FALLING EDGE EVENT (End of High Space -> Start of Low Pulse) ---
        # Packet end detected here (long silence)
        elif pin_value == 0:
            
            # If silence lasted longer than 2ms, the previous packet has ended.
            if duration > 0.002:
                res = self.emit_frame()
                
                # Clear state
                self.bits = [] 
                self.packet_start_time = None
                self.last_time = current_time
                return res

        self.last_time = current_time
        return None

    def emit_frame(self):
        # Only emit if a valid start time was captured
        if self.packet_start_time is None:
            return None

        count = len(self.bits)
        
        # Filter: Only accept 12, 15, or 20 bits
        if count in [12, 15, 20]:
            
            # --- LSB FIRST CALCULATION (Sony Standard) ---
            val_lsb = 0
            for i, bit in enumerate(self.bits):
                val_lsb += bit * (2 ** i)
            
            # --- MSB FIRST CALCULATION (Reverse Order - Raw Stream) ---
            # Treats the first received bit as the most significant
            val_msb = 0
            for i, bit in enumerate(self.bits):
                power = count - 1 - i
                val_msb += bit * (2 ** power)

            # Decoding (Based on LSB standard)
            cmd = val_lsb & 0x7F        
            addr = val_lsb >> 7         
            
            return AnalyzerFrame('sony_packet', self.packet_start_time, self.last_time, {
                'cmd': str(cmd),
                'addr': str(addr),
                'count': str(count),
                'hex_lsb': f'0x{val_lsb:X}',
                'hex_msb': f'0x{val_msb:X}'
            })
            
        return None