//wt_tb.sv wavetransform

// This testbench sends data_in = 2'd00 at positive clk and the next positive clk it sends data_in 2'd01.
`timescale 1ns/1ns

module wt_tb ();

    logic clk = 0;
    logic rst;
    logic valid_in;
    logic [1:0] data_in; // input PAM4 bits, 0,1 depending on the two, i set up 0,1,2,or-> [00], [01], etc
    logic [63:0] data_out;// smooth PAM4
    logic out_valid;

    wt dut(
        .clk(clk),
        .rst(rst),
        .valid_in(valid_in),
        .data_in(data_in),
        .data_out(data_out),
        .out_valid(out_valid)
    );

    // 5ns clock period
    always #5 clk = ~clk;

    // data_in will be 00 and 01 next clk
    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, wt_tb);

        rst = 1;
        data_in = 0;
        @(posedge clk) // t = 5
        data_in <= 2'd00;
        rst=0;
        @(negedge clk) // t = 10

        // next clk
        @(posedge clk) // t = 15
        data_in <= 2'd01;
        @(negedge clk) // t = 20


        #5;
        $finish;
    end
endmodule

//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