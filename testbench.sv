`timescale 1ns/1ps

module testbench;

logic clk;
logic rst;
logic [7:0] data_out [4];

designs dut (
    .clk(clk),
    .rst(rst),
    .data_out(data_out)
);

// Clock: 10 ns period
initial clk = 0;
always #5 clk = ~clk;

// Reset
initial begin
    
    $dumpfile("wave.vcd");
    $dumpvars(0, testbench);
    rst = 1;
    #12;
    rst = 0;
    #100;
    $finish;
end

endmodule