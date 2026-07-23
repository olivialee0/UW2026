//wt_tb.sv wavetransform

// This testbench sends data_in = 2'd00 at positive clk and the next positive clk it sends data_in 2'd01.
`timescale 1ns/1ns

module bits_to_curr_tb ();

    logic clk = 0;
    logic rst;
    logic valid_in;
    logic [1:0] data_in; // input PAM4 bits, 0,1 depending on the two, i set up 0,1,2,or-> [00], [01], etc
    logic [63:0] data_out;// smooth PAM4
    logic out_valid;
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
    always #1 clk = ~clk;

    // data_in will be 00 and 01 next clk
    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, bits_to_curr_tb); 
        fd = $fopen("current_generated.txt", "w");
        for (j = 0; j < 52; j = j + 1) begin
            $dumpvars(0, dut.comb_memory[j]);
        end
    end


    always @(posedge clk) begin
        if (!rst) begin
            $fwrite(fd, "%h\n", data_out);
        end
    end
    
    always @(dut.ready == 1) begin
        wait(dut.ready==0);
    end

    initial begin
        // design 01 01 01 11 00//
        rst = 1;
        data_in = 0;
        @(posedge clk) // t = 5
        data_in <= 2'b01;

        rst=0;
        @(negedge clk) // t = 10

        // next clk
        @(posedge clk) // t = 15
        data_in <= 2'b11;
        @(negedge clk) // t = 20

        @(posedge clk)
        data_in <= 2'b10;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b00;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b10;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b01;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        // ~10

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)



        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)



        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)



        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        // ~20

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)


        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        //~30

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        // ~ 40

        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b10;
        @(negedge clk)
        @(posedge clk)
        data_in <= 2'b11;
        @(negedge clk)
        // ~50



        #150000;
        $fclose(fd);
        $finish;
    end
endmodule

//ghp_xXCzs yCoQW7jgXMs sqr4x9QBnb WyXs3e2cqk