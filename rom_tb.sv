`timescale 1ns/1ns

module rom_tb;

    logic clk;
    logic rst;
    logic [7:0] data_out;

    rom dut (
        .clk(clk),
        .rst(rst),
        .data_out(data_out)
    );

    // Create VCD for GTKWave
    initial begin
        $dumpfile("rom.vcd");
        $dumpvars(0, rom_tb);
    end

    // 100 MHz clock
    always #5 clk = ~clk;

    initial begin
        clk = 0;
        rst = 1;

        #20;
        rst = 0;

        // Run long enough to see several periods
        #400;

        $finish;
    end

endmodule