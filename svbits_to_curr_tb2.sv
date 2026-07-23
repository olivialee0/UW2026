//wt_tb.sv wavetransform

// This testbench sends data_in = 2'd00 at positive clk and the next positive clk it sends data_in 2'd01.
`timescale 1ns/1ns

module bits_to_curr_tb ();

    logic clk = 0;
    logic rst;
    logic valid_in;
    logic [3:0] data_in; // input PAM4 bits, 0,1 depending on the two, i set up 0,1,2,or-> [00], [01], etc
    logic [63:0] data_out;// smooth PAM4
    logic out_valid;
    logic ready;
    int fd;
    int j;

    bits_to_curr dut(
        .clk(clk),
        .rst(rst),
        .valid_in(valid_in),
        .data_in(data_in),
        .data_out(data_out),
        .out_valid(out_valid)
    );

    // 5ns clock period
    always #0.5 clk = ~clk;

    // data_in will be 00 and 01 next clk
    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, bits_to_curr_tb); 
        fd = $fopen("current_generated.txt", "w");
        for (j = 0; j < 5; j = j + 1) begin
            $dumpvars(0, dut.comb);
        end
    end


    always @(posedge clk) begin
        if (!rst) begin
            $fwrite(fd, "%h\n", data_out);
        end
    end

    initial begin
        // design 0000 0001 0101 0111 1100//
        rst = 1;
        data_in = 0;
        @(posedge clk) // t = 5
        data_in <= 4'b0000;
        wait (dut.ready);
        rst=0;
        @(negedge clk) // t = 10

        // next clk
        @(posedge clk) // t = 15
        data_in <= 4'b0001;
        wait (dut.ready);
        @(negedge clk) // t = 20

        @(posedge clk)
        data_in <= 4'b0101;
        wait (dut.ready);
        @(negedge clk)

        @(posedge clk)
        data_in <= 4'b0111;
        wait (dut.ready);
        @(negedge clk)

        @(posedge clk)

        data_in <= 4'b1100;
        wait (dut.ready);
        @(negedge clk)


        #15000;
        $fclose(fd);
        $finish;
    end
endmodule

//ghp_xXCzs yCoQW7jgXMs sqr4x9QBnb WyXs3e2cqk