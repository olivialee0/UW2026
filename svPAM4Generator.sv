module pam4_encoder (
    input logic clk,
    input logic rst_n,
    input logic [1:0] data_in, // 2-bit input symbol
    output logic [1:0] pam4_level // 4-level mapped output (0, 1, 2, 3)
);

    // Combinational logic for mapping 2-bit binary to 4-level PAM4
    always_comb begin
        if (!rst_n) begin
            pam4_level = 2'b00;
        end else begin
            case (data_in)
                2'b00:   pam4_level = 2'b00; // Level 0
                2'b01:   pam4_level = 2'b01; // Level 1
                2'b10:   pam4_level = 2'b10; // Level 2
                2'b11:   pam4_level = 2'b11; // Level 3
                default: pam4_level = 2'b00; 
            endcase
        end
    end

    // Concurrent Assertions to ensure the PAM4 levels stay within valid 0-3 range
    property valid_pam4_level;
        @(posedge clk) pam4_level inside {2'b00, 2'b01, 2'b10, 2'b11};
    endproperty
    
    assert property (valid_pam4_level) 
    else $error("Invalid PAM4 level detected: %d", pam4_level);

    // Waveform monitoring
    always @(posedge clk) begin
        if (rst_n) begin
            $display("Time: %0t | Input Data: %b | PAM4 Level: %0d", 
                     $time, data_in, pam4_level);
        end
    end

endmodule