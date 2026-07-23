//bits_tb.sv
`timescale 1ns/1ns

module bits_tb ();

    logic clk = 0;
    logic rst;
    logic data_in;
    logic [1:0] data_out;

    bits dut (
        .clk(clk),
        .rst(rst),
        .data_in(data_in),
        .data_out(data_out)
    );

    // 10 ns clock period
    always #5 clk = ~clk;

    // 10 data_in values (mix of 0s and 1s) applied over 10 posedges
    logic data_seq [0:9];
    integer i;

    initial begin
        data_seq[0]=1; 
        data_seq[1]=0; 
        data_seq[2]=1; 
        data_seq[3]=1; 
        data_seq[4]=0;
        data_seq[5]=0; 
        data_seq[6]=1; 
        data_seq[7]=0; 
        data_seq[8]=1; 
        data_seq[9]=1;

        $dumpfile("wave.vcd");
        $dumpvars(0, bits_tb);

        rst     = 1;
        data_in = 0;
        @(negedge clk);   // let reset take effect through first posedge
        rst = 0;

        for (i = 0; i < 10; i = i + 1) begin
            data_in = data_seq[i];
            @(negedge clk); // hold data_in stable across the following posedge
        end

        #20;
        $finish;
    end

    initial begin
        $display("clk  rst   data_in  count data_out");
        $monitor("%b   %b      %b       %b      %b",
                 clk, rst, data_in, dut.count, data_out);
    end

endmodule