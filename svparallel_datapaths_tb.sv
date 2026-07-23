`timescale 1ns/1ps

module tb_parallel_datapaths;

    // Testbench signals
    logic        clk;
    logic        rst_n;
    logic [31:0] data_in;
    logic [15:0] lane_A_out;
    logic [15:0] lane_B_out;

    // Instantiate Device Under Test (DUT)
    parallel_datapaths dut (
        .clk        (clk),
        .rst_n      (rst_n),
        .data_in    (data_in),
        .lane_A_out (lane_A_out),
        .lane_B_out (lane_B_out)
    );

    // Clock generation (100MHz / 10ns period)
    always #5 clk = ~clk;

    // Test stimulus sequence
    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, tb_parallel_datapaths);
        // Initialize signals
        clk     = 0;
        rst_n   = 0;
        data_in = '0;

        // Apply reset
        #15 rst_n = 1;
        
        // Drive sample transactions
        @(posedge clk);
        data_in = 32'h0005_000A; // Lane A: 5, Lane B: 10
        
        @(posedge clk);
        data_in = 32'hFFFF_0005; // Lane A: 65535, Lane B: 5

        @(posedge clk);
        data_in = 32'h1234_5678; // Lane A: 4660, Lane B: 22136

        // Let final output settle
        @(posedge clk);
        #1;
        $finish;
    end

    // Concurrent self-checking scoreboard mechanism
     
     
     always @(posedge clk) begin
        // Delayed golden checks to align with DUT's 1-cycle pipeline delay
        logic [31:0] prev_data;
        prev_data <= data_in;

        // Skip checking during reset phase
        if (rst_n && (prev_data !== 'x)) begin
            #1; // Sample shortly after the clock edge
            
            // Validate Lane A (Upper 16 bits + 10)
            if (lane_A_out !== (prev_data[31:16] + 16'd10)) begin
                $error("MISMATCH on Lane A! Expected: %0d, Got: %0d", (prev_data[31:16] + 16'd10), lane_A_out);
            end

            // Validate Lane B (Lower 16 bits - 5)
            if (lane_B_out !== (prev_data[15:0] - 16'd5)) begin
                $error("MISMATCH on Lane B! Expected: %0d, Got: %0d", (prev_data[15:0] - 16'd5), lane_B_out);
            end
        end
    end

endmodule
